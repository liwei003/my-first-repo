"""Day 25: 二叉树后序遍历（迭代 + 栈）

给定二叉树的根节点 root，返回它的后序遍历结果：
先左子树、再右子树、最后根。空树返回空列表。

和 Day 21 前序、Day 24 中序凑齐三种遍历。后序迭代
有个小技巧：按「根、右、左」的顺序收集，再整体反转，
就得到「左、右、根」。
"""


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def postorder_traversal(root):
    """迭代后序遍历：先按根-右-左收集，再反转。"""
    if root is None:
        return []
    result = []
    stack = [root]
    while stack:
        node = stack.pop()
        result.append(node.val)
        # 先压左再压右，弹出顺序就是根、右、左
        if node.left is not None:
            stack.append(node.left)
        if node.right is not None:
            stack.append(node.right)
    result.reverse()
    return result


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
    # 经典示例: 1 / 右 2 / 2 的左 3 -> 后序 [3, 2, 1]
    print(postorder_traversal(build([1, None, 2, 3])))
    # 满二叉树 1..7 -> 后序 [4, 5, 2, 6, 7, 3, 1]
    print(postorder_traversal(build([1, 2, 3, 4, 5, 6, 7])))

    assert postorder_traversal(build([1, None, 2, 3])) == [3, 2, 1]
    assert postorder_traversal(build([1, 2, 3, 4, 5, 6, 7])) == [4, 5, 2, 6, 7, 3, 1]
    assert postorder_traversal(None) == []
    assert postorder_traversal(build([])) == []
    assert postorder_traversal(build([1])) == [1]
    # 只有左孩子的链: 1-2-3 后序从最深处回来
    assert postorder_traversal(build([1, 2, None, 3])) == [3, 2, 1]
    # 只有右孩子的链: 1-2-3
    assert postorder_traversal(build([1, None, 2, None, 3])) == [3, 2, 1]
    print("All tests passed.")
