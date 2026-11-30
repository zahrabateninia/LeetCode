/**
 * Definition for a binary tree node.
 * type TreeNode struct {
 *     Val int
 *     Left *TreeNode
 *     Right *TreeNode
 * }
 */
func isSymmetric(root *TreeNode) bool {
    return is2TreeSymmetric(root.Left, root.Right)
}

func is2TreeSymmetric(l, r *TreeNode) bool {
    if l == nil && r == nil {
        return true
    }
    if l == nil || r == nil {
        return false
    }

    return  l.Val == r.Val &&
        is2TreeSymmetric(l.Left, r.Right) &&
        is2TreeSymmetric(l.Right, r.Left)
}