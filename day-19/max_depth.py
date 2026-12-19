"""Day 19: 二叉树的最大深度（DFS 递归）

给定二叉树的根节点 root，返回它的最大深度：
从根节点到最远叶子节点的最长路径上的节点数。
空树深度为 0，单节点深度为 1。
"""


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def max_depth(root):
    """递归求最大深度：1 + 左右子树深度里较大的那个。"""
    if root is None:
        return 0
    return 1 + max(max_depth(root.left), max_depth(root.right))


def build(values):
    """按层序数组建树，None 表示空位（测试辅助，和 Day 18 一样）。"""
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
    # 经典示例: 3 / 9,20 / 15,7 -> 深度 3
    print(max_depth(build([3, 9, 20, None, None, 15, 7])))
    # 单节点 -> 深度 1
    print(max_depth(build([1])))

    assert max_depth(build([3, 9, 20, None, None, 15, 7])) == 3
    assert max_depth(build([1])) == 1
    assert max_depth(None) == 0
    assert max_depth(build([])) == 0
    # 只有左孩子的链: 1-2-3 -> 深度 3
    assert max_depth(build([1, 2, None, 3])) == 3
    # 满二叉树 7 个节点 -> 深度 3
    assert max_depth(build([1, 2, 3, 4, 5, 6, 7])) == 3
    # 右边更深: 1 / 右 2 / 右 3 / 右 4 -> 深度 4
    assert max_depth(build([1, None, 2, None, 3, None, 4])) == 4
    print("All tests passed.")
