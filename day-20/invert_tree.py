"""Day 20: 翻转二叉树（DFS 递归交换左右孩子）

给定二叉树的根节点 root，把每个节点的左右孩子交换，
返回翻转后的根节点。空树返回 None。
"""


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def invert_tree(root):
    """递归翻转：先交换自己的左右孩子，再翻转两棵子树。"""
    if root is None:
        return None
    root.left, root.right = root.right, root.left
    invert_tree(root.left)
    invert_tree(root.right)
    return root


def build(values):
    """按层序数组建树，None 表示空位（测试辅助，和 Day 18/19 一样）。"""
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


def to_level_order(root):
    """把树转回层序数组（去掉末尾的 None），方便和期望值对比。"""
    from collections import deque

    if root is None:
        return []
    result = []
    queue = deque([root])
    while queue:
        node = queue.popleft()
        if node is None:
            result.append(None)
            continue
        result.append(node.val)
        queue.append(node.left)
        queue.append(node.right)
    while result and result[-1] is None:
        result.pop()
    return result


if __name__ == "__main__":
    # 经典示例: 4 / 2,7 / 1,3,6,9 -> 4 / 7,2 / 9,6,3,1
    print(to_level_order(invert_tree(build([4, 2, 7, 1, 3, 6, 9]))))
    # 单节点 -> 不变
    print(to_level_order(invert_tree(build([1]))))

    assert to_level_order(invert_tree(build([4, 2, 7, 1, 3, 6, 9]))) == [4, 7, 2, 9, 6, 3, 1]
    assert to_level_order(invert_tree(build([1]))) == [1]
    assert invert_tree(None) is None
    # 只有左孩子: 1-2 -> 变成只有右孩子
    assert to_level_order(invert_tree(build([1, 2]))) == [1, None, 2]
    # 翻两次回到原样
    tree = build([3, 9, 20, None, None, 15, 7])
    assert to_level_order(invert_tree(invert_tree(tree))) == [3, 9, 20, None, None, 15, 7]
    print("All tests passed.")
