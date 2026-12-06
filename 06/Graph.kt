class Graph {
    val nodes: MutableSet<Node> = mutableSetOf()
    val edges: MutableSet<Edge> = mutableSetOf()

    fun addEdge(from: Node, to: Node) {
        edges.add(Edge(from, to))
        nodes.add(from)
        nodes.add(to)
    }

    fun addEdge(from: Int, to: Int) {
        addEdge(Node(from), Node(to))
    }

    fun getNode(id: Int): Node? {
        return nodes.find { it.id == id }
    }

    fun getEdgesConnectingTo(node: Node): List<Edge> {
        return edges.filter { it.node1 == node || it.node2 == node }
    }

    fun getNeighbors(node: Node): List<Node> {
        return getEdgesConnectingTo(node)
            .map { if (it.node1 == node) it.node2 else it.node1 }
            .filter { nodes.contains(it) }
    }

    fun getNodesByNumConnections(): List<Pair<Node, Int>> {
        val nodeConnections = mutableMapOf<Node, Int>()
        edges.forEach { edge ->
            nodeConnections[edge.node1] = nodeConnections.getOrDefault(edge.node1, 0) + 1
            nodeConnections[edge.node2] = nodeConnections.getOrDefault(edge.node2, 0) + 1
        }

        return nodeConnections.toList().sortedByDescending { it.second }
    }

    fun getCenteredNode(): Node {
        var nodeNums: List<Pair<Node, Int>>
        val nodesToIgnore = HashSet<Node>()
        var possibleMiddleNodes: List<Node>
        do {
            nodeNums = getNodesByNumConnections(nodesToIgnore)
            possibleMiddleNodes = nodeNums.filter { it.second == 4 }.map { it.first }
            nodesToIgnore.addAll(nodeNums.filter { it.second != 4 }.map { it.first })
        } while (possibleMiddleNodes.size > 1)
        return possibleMiddleNodes.first()
    }

    fun getNodesByNumConnections(nodesToIgnore: Collection<Node>): List<Pair<Node, Int>> {
        val nodeConnections = mutableMapOf<Node, Int>()
        edges
            .filter { !(nodesToIgnore.contains(it.node1) || nodesToIgnore.contains(it.node2)) }
            .forEach { edge ->
                nodeConnections[edge.node1] = nodeConnections.getOrDefault(edge.node1, 0) + 1
                nodeConnections[edge.node2] = nodeConnections.getOrDefault(edge.node2, 0) + 1
            }
        return nodeConnections.toList().sortedByDescending { it.second }
    }

    override fun toString(): String {
        return "Graph(nodes=$nodes, edges=$edges)"
    }

    fun print() {
        println(this)
    }

    companion object {
        fun buildGraph(input: String): Graph {
            val graph = Graph()
            input.lines().forEach { addLine(graph, it) }
            return graph
        }

        private fun addLine(graph: Graph, line: String) {
            if (line.isEmpty()) return
            val startingFrom = line.split("-")[0].toInt()
            val edges = line.split("-")[1].split(",")
            edges.map { it.toInt() }.forEach { graph.addEdge(startingFrom, it) }
        }
    }
}
