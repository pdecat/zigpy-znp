from zigpy.exceptions import DeliveryError


class InvalidFrame(ValueError):
    pass


class SecurityError(Exception):
    pass


class CommandNotRecognized(Exception):
    pass


class InvalidCommandResponse(DeliveryError):
    def __init__(self, message, response):
        super().__init__(message)
        self.response = response


class UnexpectedReset(Exception):
    """
    The coordinator reset without being asked to: a watchdog, a brown-out, a crash.
    Its network is down and its endpoints are gone until the application reconnects.
    """
