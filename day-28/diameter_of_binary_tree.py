"""Day 28: 二叉树的直径（DFS + 全局最大值）

给定二叉树，求直径：任意两个节点之间最长路径的边数。
这条路径不一定经过根节点。

做法：DFS 返回每个节点的高度（和 Day 19 一样），同时
用左高 + 右高更新全局最大值——经过当前节点的最长
路径就是左右高度之和。一次遍历同时算高度和直径。
"""


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def diameter_of_binary_tree(root):
    """DFS 返回高度，顺带更新直径（边数）。"""
    best = 0

    def height(node):
        nonlocal best
        if node is None:
            return 0
        left = height(node.left)
        right = height(node.right)
        best = max(best, left + right)
        return max(left, right) + 1

    height(root)
    return best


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
    # 4 -> 2 -> 1 -> 3 这条路径 3 条边
    print(diameter_of_binary_tree(build([1, 2, 3, 4, 5])))
    print(diameter_of_binary_tree(build([1, 2])))

    assert diameter_of_binary_tree(build([1, 2, 3, 4, 5])) == 3
    assert diameter_of_binary_tree(build([1, 2])) == 1
    assert diameter_of_binary_tree(None) == 0
    assert diameter_of_binary_tree(build([1])) == 0
    # 直径不经过根：最长路径 8-6-4-2-5-7-9 全在左子树内部，6 条边
    # （经过根的候选只有左高 4 + 右高 1 = 5）
    assert diameter_of_binary_tree(
        build([1, 2, 3, 4, 5, None, None, 6, None, None, 7, 8, None, None, 9])
    ) == 6
    # 退化成链表：4 个节点直径 3
    assert diameter_of_binary_tree(build([1, 2, None, 3, None, 4])) == 3
    print("All tests passed.")
