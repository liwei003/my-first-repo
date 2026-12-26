"""Day 26: 验证二叉搜索树（递归 + 上下界）

给定二叉树的根节点 root，判断它是不是二叉搜索树（BST）：
左子树所有节点 < 根 < 右子树所有节点，且左右子树
本身也都是 BST。空树视为有效。

关键是不能只和直接孩子比：每个节点都要落在一个
(下界, 上界) 开区间里，往左走收紧上界，往右走
收紧下界。
"""


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def is_valid_bst(root):
    """递归验证：每个节点必须严格落在 (low, high) 区间内。"""

    def check(node, low, high):
        if node is None:
            return True
        if not (low < node.val < high):
            return False
        return check(node.left, low, node.val) and check(node.right, node.val, high)

    return check(root, float("-inf"), float("inf"))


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
    # 合法 BST: 2 / 左 1 / 右 3 -> True
    print(is_valid_bst(build([2, 1, 3])))
    # 不合法: 5 的右孩子 1 小于根 -> False
    print(is_valid_bst(build([5, 1, 4, None, None, 3, 6])))

    assert is_valid_bst(build([2, 1, 3])) is True
    assert is_valid_bst(build([5, 1, 4, None, None, 3, 6])) is False
    assert is_valid_bst(None) is True
    assert is_valid_bst(build([1])) is True
    # 只看父子会漏掉的：6 在 5 的右子树里却小于 5
    assert is_valid_bst(build([5, 4, 6, None, None, 3, 7])) is False
    # 相等不算合法（严格小于/大于）
    assert is_valid_bst(build([2, 2, 2])) is False
    # 更深的合法 BST
    assert is_valid_bst(build([4, 2, 6, 1, 3, 5, 7])) is True
    print("All tests passed.")
