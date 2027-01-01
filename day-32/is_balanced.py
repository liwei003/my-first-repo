"""Day 32: 平衡二叉树（DFS 递归，一次遍历）

每个节点的左右子树高度差都不超过 1。
做法：递归返回高度，不平衡时返回 -1 提前上报，
一趟遍历同时算高度和判平衡，O(n)。
"""

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def build(values):
    """按层序数组建树，None 表示空位（测试辅助，和前面几天一样）。"""
    from collections import deque
    if not values or values[0] is None:
        return None
    root = TreeNode(values[0]); queue = deque([root]); i = 1
    while queue and i < len(values):
        node = queue.popleft()
        if i < len(values) and values[i] is not None:
            node.left = TreeNode(values[i]); queue.append(node.left)
        i += 1
        if i < len(values) and values[i] is not None:
            node.right = TreeNode(values[i]); queue.append(node.right)
        i += 1
    return root

def is_balanced(root):
    def height(node):
        if node is None:
            return 0
        left = height(node.left)
        if left == -1:
            return -1
        right = height(node.right)
        if right == -1 or abs(left - right) > 1:
            return -1
        return 1 + max(left, right)
    return height(root) != -1


if __name__ == "__main__":
    print(is_balanced(build([3, 9, 20, None, None, 15, 7])))
    print(is_balanced(build([1, 2, 2, 3, 3, None, None, 4, 4])))
    assert is_balanced(build([3, 9, 20, None, None, 15, 7])) is True
    assert is_balanced(build([1, 2, 2, 3, 3, None, None, 4, 4])) is False
    assert is_balanced(None) is True
    assert is_balanced(build([1, None, 2, None, 3])) is False
    print("All tests passed.")
