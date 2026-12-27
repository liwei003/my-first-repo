"""Day 27: 路径总和（DFS 递归）

给定二叉树根节点 root 和目标和 target，判断是否存在一条
从根到叶子的路径，路径上节点值之和等于 target。

做法：每往下走一层，就把当前节点值从 target 里减掉；
到叶子时看剩下的是否正好等于叶子值。注意必须是到叶子
的完整路径，中途凑够不算，空树也没有路径。
"""


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def has_path_sum(root, target):
    """DFS：target 逐层扣减，叶子处判断是否扣完。"""
    if root is None:
        return False
    if root.left is None and root.right is None:
        return root.val == target
    rest = target - root.val
    return has_path_sum(root.left, rest) or has_path_sum(root.right, rest)


def build(values):
    """按层序数组建树，None 表示空位（测试辅助，和前面几天一样）。"""
    from collections import deque

    if not values or values[0] is None:
        return None
    root = TreeNode(values[0])
    queue = deque([root])
    i = 1
    while queue and i < len(values):
        node = queue.popleft()
        if i < len(values) and values[i] is not None:
            node.left = TreeNode(values[i])
            queue.append(node.left)
        i += 1
        if i < len(values) and values[i] is not None:
            node.right = TreeNode(values[i])
            queue.append(node.right)
        i += 1
    return root


if __name__ == "__main__":
    # 5 -> 4 -> 11 -> 2 这条路径和为 22
    tree = build([5, 4, 8, 11, None, 13, 4, 7, 2, None, None, None, 1])
    print(has_path_sum(tree, 22))
    print(has_path_sum(tree, 5))

    assert has_path_sum(tree, 22) is True
    # 中途凑够不算：5 单独不构成根到叶路径
    assert has_path_sum(tree, 5) is False
    assert has_path_sum(None, 0) is False
    assert has_path_sum(build([1]), 1) is True
    assert has_path_sum(build([1]), 2) is False
    # 含负数：1 -> -2 -> 1 路径和为 0
    assert has_path_sum(build([1, -2, -3, 1, 3, -2, None, -1]), 0) is False
    assert has_path_sum(build([1, 2]), 3) is True
    print("All tests passed.")
