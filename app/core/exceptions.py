
"""
Centralised exception definitions for HUMAN-AI CONTROL.

Developed by AAMUSH TECHNOLOGIES.
Developer: Dr. James K. Mushi, PhD.
"""


class HumanAIControlError(Exception):
    """Base exception for platform errors."""

    def __init__(
        self,
        message: str,
        code: str = "PLATFORM_ERROR"
    ):
        self.message = message
        self.code = code
        super().__init__(message)


class AuthenticationError(HumanAIControlError):
    """Raised when authentication fails."""

    def __init__(self, message="Authentication failed."):
        super().__init__(
            message,
            code="AUTHENTICATION_ERROR"
        )


class AuthorizationError(HumanAIControlError):
    """Raised when an operation is not authorised."""

    def __init__(self, message="Operation not authorised."):
        super().__init__(
            message,
            code="AUTHORIZATION_ERROR"
        )


class AgentNotFoundError(HumanAIControlError):
    """Raised when a registered AI agent cannot be found."""

    def __init__(self, message="AI agent not found."):
        super().__init__(
            message,
            code="AGENT_NOT_FOUND"
        )


class PolicyViolationError(HumanAIControlError):
    """Raised when an action violates an approved policy."""

    def __init__(self, message="Policy violation detected."):
        super().__init__(
            message,
            code="POLICY_VIOLATION"
        )


class EmergencyInterventionError(HumanAIControlError):
    """Raised when an emergency intervention fails."""

    def __init__(self, message="Emergency intervention failed."):
        super().__init__(
            message,
            code="EMERGENCY_INTERVENTION_ERROR"
        )
