#!/usr/bin/env python3
"""Cartesian tree — min-heap ordered BST built in O(n) from array."""

class CTNode:
    __slots__ = ("val","idx","left","right")
    def __init__(self, val, idx): self.val=val; self.idx=idx; self.left=self.right=None

def build_cartesian(arr):
    if not arr: return None
    stk = []
    for i, v in enumerate(arr):
        node = CTNode(v, i); last = None
        while stk and stk[-1].val > v:
            last = stk.pop()
        node.left = last
        if stk: stk[-1].right = node
        stk.append(node)
    return stk[0]

def inorder(n):
    if not n: return []
    return inorder(n.left) + [n.val] + inorder(n.right)

def main():
    arr = [3,2,6,1,9]
    root = build_cartesian(arr)
    print(f"Root: {root.val} (min of array)")
    print(f"Inorder: {inorder(root)}")

if __name__ == "__main__": main()
