"""Day 31: 二叉树的最小深度（DFS 递归）

从根到最近叶子节点的最短路径上的节点数。
注意：只有一侧孩子时不能把空侧算作深度 0，
必须沿有孩子的那侧走，这点和 Day 19 最大深度不同。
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

def min_depth(root):
    if root is None:
        return 0
    if root.left is None:
        return 1 + min_depth(root.right)
    if root.right is None:
        return 1 + min_depth(root.left)
    return 1 + min(min_depth(root.left), min_depth(root.right))


if __name__ == "__main__":
    print(min_depth(build([3, 9, 20, None, None, 15, 7])))
    print(min_depth(build([2, None, 3, None, 4])))
    assert min_depth(build([3, 9, 20, None, None, 15, 7])) == 2
    assert min_depth(build([2, None, 3, None, 4])) == 3
    assert min_depth(None) == 0
    assert min_depth(build([1])) == 1
    print("All tests passed.")
