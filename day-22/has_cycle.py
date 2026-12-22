"""Day 22: 环形链表（快慢指针）

给定一个链表的头节点 head，判断链表中是否有环：
如果某个节点能通过一直走 next 再次到达，就是有环。
有环返回 True，无环返回 False。

快慢指针：慢指针每次走 1 步，快指针每次走 2 步。
无环时快指针先到终点（None）；有环时快指针会在环里
追上慢指针——相对速度每轮差 1 步，必然相遇。
"""


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def has_cycle(head):
    """快慢指针判环：相遇即有环，快指针到 None 即无环。"""
    slow = head
    fast = head
    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            return True
    return False


def build(values, pos=-1):
    """按数组建链表；pos >= 0 时尾节点连回下标 pos 的节点（成环），
    pos = -1 表示无环。测试辅助。"""
    if not values:
        return None
    nodes = [ListNode(v) for v in values]
    for i in range(len(nodes) - 1):
        nodes[i].next = nodes[i + 1]
    if pos >= 0:
        nodes[-1].next = nodes[pos]
    return nodes[0]


if __name__ == "__main__":
    # 3 -> 2 -> 0 -> -4 -> 连回 2，有环
    print(has_cycle(build([3, 2, 0, -4], pos=1)))
    # 1 -> 2 -> None，无环
    print(has_cycle(build([1, 2])))

    assert has_cycle(build([3, 2, 0, -4], pos=1)) is True
    assert has_cycle(build([1, 2])) is False
    assert has_cycle(None) is False
    assert has_cycle(build([1])) is False
    # 单节点自环
    assert has_cycle(build([1], pos=0)) is True
    # 两节点成环: 1 -> 2 -> 1
    assert has_cycle(build([1, 2], pos=0)) is True
    # 长链无环
    assert has_cycle(build(list(range(100)))) is False
    # 长链尾连回中间
    assert has_cycle(build(list(range(100)), pos=50)) is True
    print("All tests passed.")
