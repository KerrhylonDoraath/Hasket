class Operation:
    validOperations = ["INSERT", "REMOVE", "NEW_LINE"]
    def __init__(self, lineNumber: int, operation: str, parameters: tuple):
        self.lineNumber = lineNumber
        if operation in Operation.validOperations:
            self.operation = operation
        else:
            self.operation = "INVALID"
        self.parameters = parameters

    def __repr__(self):
        return f"Operation: {self.operation}, Parameters: {self.parameters}\n"