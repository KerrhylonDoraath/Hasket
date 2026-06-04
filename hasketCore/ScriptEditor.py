##ScriptEditor - A class for interfacing with text

from hasketCore.LinkedList import DLinkedList, OperationNode
from hasketCore.types import *
from hasketCore.Utils import fold

"""
What attribute does a file need?
Title
Path
Modified?

If I store this as raw text, then I should be able to track an undo/redo?
"""
class ScriptEditor:
    def __init__(self):
        self.title: str = "Untitled"
        self.path: str | None = None
        self.modified: bool = False

        self.operationStack: list[Operation] = []
        self.stackPointer = 0
        self.fileContents: list[str] = [""]

    def loadScript(self, fileInput: str) -> str:
        raise Exception("Not ScriptEditor.loadScript not implemented.")

    def getDisplayName(self) -> str:
        """
        Gets the title of the current file.
        Appends a star to the front if it is edited.

        Returns:
            str: title of the file
        """
        if self.modified:
            return "*" + self.title
        else:
            return self.title

    def formPath(self) -> str | None:
        """Creates a formatted path for the file."""
        #Windows Convention
        return self.path + "\\" + self.title

    def setFilePath(self, newFilePath: str) -> None:
        """sets the file path."""
        self.path = newFilePath

    def undoOperation(self) -> None:
        if self.stackPointer == -1:
            return
        operation = self.operationStack[self.stackPointer]
        opType = operation.operation
        match opType:
            case "INSERT":
                pass
            case "REMOVE":
                pass
            case "NEW_LINE":
                pass
            case _:
                pass

        self.stackPointer -= 1

    def applyOperation(self, operation: Operation) -> None:
        workingLine = self.fileContents[operation.lineNumber]
        opType = operation.operation
        match opType:
            case "INSERT":
                retStringA = workingLine[:operation.parameters[0]]
                retStringB = workingLine[operation.parameters[0]:]
                workingLine = (retStringA +
                                fold([x for x in operation.parameters[1:]]) +
                                retStringB)
            case "REMOVE": ##We only care about 2 parameters
                removedString = workingLine[operation.parameters[0]:operation.parameters[1]]

                workingLine = (workingLine[:operation.parameters[0]] +
                                workingLine[operation.parameters[1]:])

                operation.parameters = (operation.parameters[0],
                                        operation.parameters[1],
                                        removedString)
                pass
            case "NEW_LINE":
                lineOne = workingLine[:operation.parameters[0]]
                lineTwo = workingLine[operation.parameters[0]:]
                if len(lineOne) == 0:
                    lineOne += "\n"
                elif lineOne[-1] != "\n":
                    lineOne += "\n"

                workingLine = lineOne

                if len(lineTwo) == 0:
                    lineTwo += "\n"
                elif lineTwo[-1] != "\n":
                    lineTwo += "\n"

                firstPartition = self.fileContents[:operation.lineNumber]
                secondPartition = self.fileContents[operation.lineNumber+1:]
                self.fileContents = (firstPartition +
                                     [lineOne] +
                                     [lineTwo] +
                                     secondPartition)
            case _:
                pass
        self.fileContents[operation.lineNumber] = workingLine

if __name__ == "__main__":
    mScriptEdit = ScriptEditor()
    mScriptEdit.fileContents=["Hello World.\n", "This is my text information.\n", "I don't know how well this is going to work...\n", "So let's give it a go!\n", ""]
    mOperation = Operation(3, "NEW_LINE", tuple([23]))
    mScriptEdit.applyOperation(mOperation)
    mOperation = Operation(4, "INSERT", (1, "Well whaddya know..."))
    mScriptEdit.applyOperation(mOperation)
    print(fold(mScriptEdit.fileContents))