data class Edge(
    val node1: Node,
    val node2: Node,
) {
    operator fun contains(node: Node?): Boolean {
        return node == node1 || node == node2
    }
}
