from list_node import ListNode

class Solution:
    def deleteDuplicates(self, head: ListNode | None) -> ListNode | None:
        pointer1 = head
        pointer2 = pointer1.next if pointer1 else None

        while pointer2:
            if pointer1.val == pointer2.val:
                pointer1.next = pointer2.next
            else:
                pointer1 = pointer1.next
            
            pointer2 = pointer2.next

        return head