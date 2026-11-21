class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def sortList(head):
    if not head:
        return head

    # Step 1: Put all values from the linked list into a normal Python list
    values = []
    current = head
    while current:
        values.append(current.val)
        current = current.next

    # Step 2: Use Python's built-in sort function directly
    values.sort()

    # Step 3: Put the sorted values back into the linked list nodes
    current = head
    for val in values:
        current.val = val
        current = current.next

    return head


# --- Testing with your example [4, 2, 1, 3] ---
def print_list(node):
    res = []
    while node:
        res.append(node.val)
        node = node.next
    print(res)


# Build linked list: 4 -> 2 -> 1 -> 3
head = ListNode(4, ListNode(2, ListNode(1, ListNode(3))))

sorted_head = sortList(head)
print_list(sorted_head)  # Output: [1, 2, 3, 4]