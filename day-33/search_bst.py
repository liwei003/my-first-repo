"""Day 33: 二叉搜索树中的搜索（利用有序性）

在 BST 里找值为 val 的节点，找到返回该节点，找不到返回 None。
左小右大：比当前小往左、比当前大往右，
每步砍掉一半，平均 O(log n)，和 Day 4 二分查找同理。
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

def search_bst(root, val):
    node = root
    while node is not None and node.val != val:
        node = node.left if val < node.val else node.right
    return node


if __name__ == "__main__":
    tree = build([4, 2, 7, 1, 3])
    print(search_bst(tree, 2).val)
    print(search_bst(tree, 5))
    assert search_bst(tree, 2).val == 2
    assert search_bst(tree, 5) is None
    assert search_bst(None, 1) is None
    assert search_bst(tree, 4) is tree
    print("All tests passed.")
