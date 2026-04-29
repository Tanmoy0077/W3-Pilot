class StreamProcessingError(Exception):
    """Base exception for stream processing errors."""
    pass


class UnhandledBlockTypeError(StreamProcessingError):
    """Raised when an unhandled block type is encountered in a step."""
    
    def __init__(self, step: str, block_type: str):
        self.step = step
        self.block_type = block_type
        super().__init__(f"Unhandled block type '{block_type}' in step '{step}'")


class UnhandledStepError(StreamProcessingError):
    """Raised when an unhandled step is encountered."""
    
    def __init__(self, step: str):
        self.step = step
        super().__init__(f"Unhandled step '{step}'")