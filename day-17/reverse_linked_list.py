"""Day 17: 反转链表（迭代三指针）"""


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def reverse_list(head):
    """反转单链表，返回新的头节点。O(n) 时间，O(1) 额外空间。"""
    prev = None
    curr = head
    while curr is not None:
        nxt = curr.next  # 先存下下一个，不然改了 next 就断链了
        curr.next = prev  # 当前节点指向前一个
        prev = curr       # prev 前进一步
        curr = nxt        # curr 前进一步
    return prev


def build(values):
    """把列表建成链表，返回头节点（测试辅助）。"""
    head = None
    for value in reversed(values):
        head = ListNode(value, head)
    return head


def to_list(head):
    """把链表读回列表（测试辅助）。"""
    values = []
    while head is not None:
        values.append(head.val)
        head = head.next
    return values


if __name__ == "__main__":
    print(to_list(reverse_list(build([1, 2, 3, 4, 5]))))
    print(to_list(reverse_list(build([1, 2]))))

    assert to_list(reverse_list(build([1, 2, 3, 4, 5]))) == [5, 4, 3, 2, 1]
    assert to_list(reverse_list(build([1, 2]))) == [2, 1]
    assert to_list(reverse_list(build([1]))) == [1]
    assert to_list(reverse_list(build([]))) == []
    assert to_list(reverse_list(build([1, 1, 2, 3]))) == [3, 2, 1, 1]
    print("All tests passed.")
