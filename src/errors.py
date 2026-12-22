import os
import json
from pydantic import ValidationError


class ErrorMessage(Exception):
    """A custom exception that retrieves an clear error message, either from
    an external file or Error type.

    Variables:
        message:    The message that will be displayed for a given error.
    """

    def __init__(self, message: str) -> None:
        """Set the error message."""
        self.message = message

    def __str__(self) -> str:
        """Return the message."""
        return self.message

    @classmethod
    def from_key(self, key: str, add: str | None = None) -> "ErrorMessage":
        """Retrieve an error message corresponding to the given identifier.
        Some messages require an extra string for clarification, e.g.: the
        name of the node which produced the error.

        Args:
            key:    the key used to identify the message in the dictionary.
            add:    the extra string to place inside the message.

        Returns:
            a ErrorMessage instance with the retrieved message, or a
                specific message if an error occurs.
        """
        cwd = os.getcwd()
        try:
            with open(cwd + '/data/messages.json', 'r') as f:
                doc = json.load(f)
                msg: str = doc[key]
                if "{}" in msg:
                    if add is not None:
                        msg = msg.replace("{}", add)
                    else:
                        msg = f"Error message {key} requires a parameter"
        except KeyError as e:
            msg = "No error message found with this key: " + str(e)
        except OSError as e:
            msg = str(e).split(']')[1].strip()
        return ErrorMessage(msg)

    @classmethod
    def process(self, ve: ValidationError) -> "ErrorMessage":
        """Retrieve the error message of a Pydantic ValidationError and
        display it more clearly.

        The data will differ depending on what part of the code the error
        is raised by, and the content of the error object.

        Args:
            ve:    the ValidationError object.

        Returns:
            a ErrorMessage instance with the ValidationError's message.
        """
        err_msg: str
        loc_str: str
        err = ve.errors()[0]
        err_msg = err['msg']
        if ',' in err_msg:
            err_msg = err_msg.split(', ')[1]
        loc = err['loc']
        if loc and type(loc[0]).__name__ == 'str':
            loc_str = str(loc[0])
            err_msg = "For variable '" + loc_str + "': " + err_msg
        return ErrorMessage(err_msg)


class ParserError(Exception):
    """A custom exception that stores a message describing the error,
    as well as the file and the line in which it occured.

    Variables:
        message:    The error message.
        filename:   The name of the file in which the error is found.
        linenum:    The number of the line where the error is found.
    """
    filename: str
    linenum: int

    def __init__(self, filepath: str, line_number: int, message: str) -> None:
        """Create the ParserError, store the filename."""
        if '/' in filepath:
            self.filename = filepath.split('/')[-1]
        else:
            self.filename = filepath
        self.linenum = line_number
        self.message = message

    def __str__(self) -> str:
        """Return the full message to display when an error is produced."""
        endstr = (f"An error was found in file '{self.filename}' ")
        if self.linenum == -1:
            endstr += "after reading the file"
        else:
            endstr += f"at line {self.linenum}"
        endstr += f":\n    {self.message}."
        return endstr


class StageException(Exception):
    """A custom type of exception that stores at what stage of the program
    the error occurs."""
    stage: str

    def __init__(self, message: str, stage: str) -> None:
        """Set the message and the stage of the error."""
        self.message = message
        self.stage = stage

    def __str__(self) -> str:
        """Return a valid string output"""
        return f"An error occured during {self.stage}:\n    {self.message}."


class PathFindingError(StageException):
    """A custom StageException that is raised when an error occurs during
    the pathfinding process."""

    def __init__(self, message: str) -> None:
        """Set the stage as path finding, and set the message."""
        super().__init__(message, "path finding")


class MovementError(StageException):
    """A custom StageException that is raised when an error occurs during
    the drone movement process."""

    def __init__(self, message: str) -> None:
        """Set the stage as drone movement, and set the message."""
        super().__init__(message, "drone movement")
