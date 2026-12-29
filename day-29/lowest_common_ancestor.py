"""Day 29: 二叉树的最近公共祖先（DFS 递归）

给定二叉树和其中两个节点 p、q，找它们的最近公共祖先：
同时是 p、q 祖先且深度最大的节点（节点可以是自己的祖先）。

做法：DFS 自底向上汇报。当前节点是 p 或 q 就报自己；
左右子树各报一个上来，说明 p、q 分居两侧，当前节点
就是最近公共祖先；只有一侧有报告就把那侧的报告往上传。
"""


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def lowest_common_ancestor(root, p, q):
    """DFS：p、q 分居左右子树时当前节点即答案。"""
    if root is None or root is p or root is q:
        return root
    left = lowest_common_ancestor(root.left, p, q)
    right = lowest_common_ancestor(root.right, p, q)
    if left is not None and right is not None:
        return root
    return left if left is not None else right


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


def find(root, val):
    """按值找节点（测试辅助，本题节点值不重复）。"""
    if root is None or root.val == val:
        return root
    return find(root.left, val) or find(root.right, val)


if __name__ == "__main__":
    tree = build([3, 5, 1, 6, 2, 0, 8, None, None, 7, 4])
    print(lowest_common_ancestor(tree, find(tree, 5), find(tree, 1)).val)
    print(lowest_common_ancestor(tree, find(tree, 5), find(tree, 4)).val)

    # p、q 分居根两侧 -> 根 3
    assert lowest_common_ancestor(tree, find(tree, 5), find(tree, 1)).val == 3
    # 5 本身是 4 的祖先 -> 5
    assert lowest_common_ancestor(tree, find(tree, 5), find(tree, 4)).val == 5
    # 同在左子树深处：6 和 7 的最近公共祖先是 5
    assert lowest_common_ancestor(tree, find(tree, 6), find(tree, 7)).val == 5
    # 同在右子树：0 和 8 的最近公共祖先是 1
    assert lowest_common_ancestor(tree, find(tree, 0), find(tree, 8)).val == 1
    print("All tests passed.")
