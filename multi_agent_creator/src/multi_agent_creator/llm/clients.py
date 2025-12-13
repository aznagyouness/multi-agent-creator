import logging
from typing import Optional
from helpers.config import get_settings  # Your existing settings importer
from crewai import LLM

# Setup logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class LLMInitializationError(Exception):
    """Custom exception for LLM initialization failures"""
    pass

def create_deepseek_llm(
    model_name: str,
    temperature: float,
    max_tokens: Optional[int] = None,
    custom_name: str = "LLM"
) -> Optional[LLM]:
    """
    Safely create a DeepSeek LLM instance with comprehensive error handling
    
    Args:
        model_name: DeepSeek model ID (e.g., "deepseek-chat", "deepseek-reasoner")
        temperature: Generation temperature (0.0 to 2.0)
        max_tokens: Maximum tokens to generate
        custom_name: Name for logging purposes
    
    Returns:
        LLM instance or None if initialization fails
    """
    try:
        # 1. Get and validate settings
        settings = get_settings()
        
        # 2. Validate critical configuration
        if not settings.DEEPSEEK_API_KEY:
            raise ValueError(f"DEEPSEEK_API_KEY is not configured in settings")
        
        if not settings.DEEPSEEK_API_URL:
            raise ValueError(f"DEEPSEEK_API_URL is not configured in settings")
        
        # 3. Validate temperature range
        if not 0.0 <= temperature <= 2.0:
            logger.warning(f"Temperature {temperature} is outside recommended range 0.0-2.0")
        
        # 4. Create LLM instance
        logger.info(f"Initializing {custom_name} with model: {model_name}")
        
        llm_config = {
            "model": model_name,
            "base_url": settings.DEEPSEEK_API_URL,
            "api_key": settings.DEEPSEEK_API_KEY,
            "temperature": temperature,
        }
        
        # Add max_tokens only if provided
        if max_tokens:
            if max_tokens < 1 or max_tokens > 128000:
                logger.warning(f"max_tokens {max_tokens} may be outside valid range")
            llm_config["max_tokens"] = max_tokens
        
        # Create the LLM instance
        llm_instance = LLM(**llm_config)
        
        # 5. Test connection with a simple validation (optional)
        try:
            # Quick validation without actual API call
            if not llm_instance.model:
                raise LLMInitializationError(f"LLM model attribute not set properly")
        except Exception as validation_error:
            logger.warning(f"Validation check for {custom_name} had issues: {validation_error}")
        
        logger.info(f"Successfully initialized {custom_name}")
        return llm_instance
        
    except ValueError as ve:
        # Configuration errors
        logger.error(f"Configuration error for {custom_name}: {ve}")
        raise LLMInitializationError(f"Configuration error: {ve}")
        
    except ImportError as ie:
        # Dependency errors
        logger.error(f"Import error for {custom_name}: {ie}")
        raise LLMInitializationError(f"Missing dependency: {ie}")
        
    except KeyError as ke:
        # Missing settings
        logger.error(f"Missing setting for {custom_name}: {ke}")
        raise LLMInitializationError(f"Missing configuration: {ke}")
        
    except Exception as e:
        # Catch-all for unexpected errors
        logger.error(f"Unexpected error initializing {custom_name} with model {model_name}: {str(e)}", 
                    exc_info=True)  # Includes full traceback in logs
        raise LLMInitializationError(f"Failed to initialize {custom_name}: {str(e)}")

# Initialize LLMs with error handling
try:
    settings = get_settings()
    
    # 1. General Purpose LLM
    deepseek_general_llm = create_deepseek_llm(
        model_name=settings.GENERATION_MODEL_ID,  # e.g., "deepseek-chat"
        temperature=0.3,
        max_tokens=settings.GENERATION_DAFAULT_MAX_TOKENS,
        custom_name="General LLM"
    )
    
    # 2. Reasoning LLM
    deepseek_reasoning_llm = create_deepseek_llm(
        model_name="deepseek-reasoner",
        temperature=0.1,  # Lower for deterministic reasoning    # Low temperature for analytical tasks    # For coding tasks
        max_tokens=settings.GENERATION_DAFAULT_MAX_TOKENS,
        custom_name="Reasoning LLM"
    )
    
    logger.info("All LLM instances initialized successfully")
    
except LLMInitializationError as lie:
    # Critical failure during initialization
    logger.critical(f"Critical LLM initialization failed: {lie}")
    
    # Set to None to allow graceful degradation
    deepseek_general_llm = None
    deepseek_reasoning_llm = None
    deepseek_coder_llm = None
    
    # Optional: Re-raise if you want startup to fail completely
    # raise
except Exception as e:
    # Unexpected startup error
    logger.critical(f"Unexpected startup error: {e}", exc_info=True)
    deepseek_general_llm = None
    deepseek_reasoning_llm = None
    deepseek_coder_llm = None