from hasketCore.types import Operation

class OperationNode:
    def __init__(self, nodeContents: Operation):
        self.contents: Operation = nodeContents
        self.next: None | OperationNode = None
        self.prev: None | OperationNode = None

class DLinkedList:
    def __init__(self):
        self.head: OperationNode | None = None
        self.tail: OperationNode | None = None

    def addNode(self, newNode: OperationNode):
        newNode.prev = self.tail
        if self.tail:
            self.tail.next = newNode
        if not self.head:
            self.head = newNode

    def removeNode(self, searchContents, currentNode: OperationNode | None) -> OperationNode:
        if currentNode:
            if currentNode.contents == searchContents:
                if currentNode.prev:
                    currentNode.prev.next = currentNode.next
                if currentNode.next:
                    currentNode.next.prev = currentNode.prev
            else:
                if currentNode.next:
                    self.removeNode(searchContents, self.traverseF(currentNode))
            if self.head == currentNode:
                self.head = currentNode.next
            if self.tail == currentNode:
                self.tail = currentNode.prev
        return currentNode

    def traverseF(self, currentNode: OperationNode | None) -> OperationNode | None:
        if currentNode:
            return currentNode.next
        return self.head

    def traverseB(self, currentNode: OperationNode | None) -> OperationNode | None:
        if currentNode:
            return currentNode.prev
        return self.tail