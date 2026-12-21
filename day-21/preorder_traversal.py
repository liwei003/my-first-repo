"""Day 21: 二叉树前序遍历（迭代 + 栈）

给定二叉树的根节点 root，返回它的前序遍历结果：
先根、再左子树、最后右子树。空树返回空列表。

前三天都是递归/队列，这次用显式栈模拟递归：
栈是后进先出，所以压栈时先压右孩子、再压左孩子，
这样弹出的顺序才是先左后右。
"""


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def preorder_traversal(root):
    """迭代前序遍历：栈里存待访问节点，先压右、后压左。"""
    if root is None:
        return []
    result = []
    stack = [root]
    while stack:
        node = stack.pop()
        result.append(node.val)
        # 先压右孩子，再压左孩子，左孩子先被弹出
        if node.right is not None:
            stack.append(node.right)
        if node.left is not None:
            stack.append(node.left)
    return result


def build(values):
    """按层序数组建树，None 表示空位（测试辅助，和 Day 18/19/20 一样）。"""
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
    # 经典示例: 1 / 右 2 / 2 的左 3 -> 前序 [1, 2, 3]
    print(preorder_traversal(build([1, None, 2, 3])))
    # 满二叉树 1..7 -> 前序 [1, 2, 4, 5, 3, 6, 7]
    print(preorder_traversal(build([1, 2, 3, 4, 5, 6, 7])))

    assert preorder_traversal(build([1, None, 2, 3])) == [1, 2, 3]
    assert preorder_traversal(build([1, 2, 3, 4, 5, 6, 7])) == [1, 2, 4, 5, 3, 6, 7]
    assert preorder_traversal(None) == []
    assert preorder_traversal(build([])) == []
    assert preorder_traversal(build([1])) == [1]
    # 只有左孩子的链: 1-2-3 -> [1, 2, 3]
    assert preorder_traversal(build([1, 2, None, 3])) == [1, 2, 3]
    # 只有右孩子的链: 1-2-3 -> [1, 2, 3]
    assert preorder_traversal(build([1, None, 2, None, 3])) == [1, 2, 3]
    print("All tests passed.")
