"""Day 24: 二叉树中序遍历（迭代 + 栈）

给定二叉树的根节点 root，返回它的中序遍历结果：
先左子树、再根、最后右子树。空树返回空列表。

和 Day 21 前序遍历同是显式栈，差别在访问时机：
前序是弹出就访问；中序要先一路压栈走到最左，
弹一个访问一个，再转向它的右子树重复这个过程。
"""


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def inorder_traversal(root):
    """迭代中序遍历：先压左链，弹出访问，再转右子树。"""
    result = []
    stack = []
    node = root
    while node is not None or stack:
        # 一路向左，把沿途节点都压栈
        while node is not None:
            stack.append(node)
            node = node.left
        # 栈顶是最左的未访问节点，访问它
        node = stack.pop()
        result.append(node.val)
        # 转向右子树，重复向左压栈
        node = node.right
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
    # 经典示例: 1 / 右 2 / 2 的左 3 -> 中序 [1, 3, 2]
    print(inorder_traversal(build([1, None, 2, 3])))
    # 满二叉树 1..7 -> 中序 [4, 2, 5, 1, 6, 3, 7]
    print(inorder_traversal(build([1, 2, 3, 4, 5, 6, 7])))

    assert inorder_traversal(build([1, None, 2, 3])) == [1, 3, 2]
    assert inorder_traversal(build([1, 2, 3, 4, 5, 6, 7])) == [4, 2, 5, 1, 6, 3, 7]
    assert inorder_traversal(None) == []
    assert inorder_traversal(build([])) == []
    assert inorder_traversal(build([1])) == [1]
    # 只有左孩子的链: 3-2-1 中序从最深处回来
    assert inorder_traversal(build([1, 2, None, 3])) == [3, 2, 1]
    # 只有右孩子的链: 1-2-3
    assert inorder_traversal(build([1, None, 2, None, 3])) == [1, 2, 3]
    print("All tests passed.")
