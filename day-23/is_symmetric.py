"""Day 23: 对称二叉树（双指针递归）

给定二叉树的根节点 root，判断它是否轴对称：
沿根节点竖线对折，左右两边结构和值都重合。
空树视为对称。

关键不是分别判断左右子树，而是成对比较镜像位置：
左子树的左孩子要和右子树的右孩子比，
左子树的右孩子要和右子树的左孩子比。
"""


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def is_symmetric(root):
    """成对递归比较镜像节点。"""
    def mirror(a, b):
        if a is None and b is None:
            return True
        if a is None or b is None:
            return False
        if a.val != b.val:
            return False
        return mirror(a.left, b.right) and mirror(a.right, b.left)

    if root is None:
        return True
    return mirror(root.left, root.right)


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
    # 对称: 1 / 2,2 / 3,4,4,3
    print(is_symmetric(build([1, 2, 2, 3, 4, 4, 3])))
    # 不对称: 右边 2 只有右孩子 3，左边 2 只有右孩子 3，镜像对不上
    print(is_symmetric(build([1, 2, 2, None, 3, None, 3])))

    assert is_symmetric(build([1, 2, 2, 3, 4, 4, 3])) is True
    assert is_symmetric(build([1, 2, 2, None, 3, None, 3])) is False
    assert is_symmetric(None) is True
    assert is_symmetric(build([1])) is True
    assert is_symmetric(build([1, 2, 2])) is True
    assert is_symmetric(build([1, 2, 3])) is False
    assert is_symmetric(build([1, 2, None])) is False
    # 结构对称但深层值不同
    assert is_symmetric(build([1, 2, 2, 3, 4, 4, 5])) is False
    print("All tests passed.")
