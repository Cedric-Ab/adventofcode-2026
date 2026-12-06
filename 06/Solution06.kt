import Graph.Companion.buildGraph

fun readFile(): Graph {
    val file_name = "06/input.txt"
    val input = java.io.File(file_name).readText()
    val graph = buildGraph(input)
    return graph
}

fun readExample(): Graph {
    val input = """
        7-8
        6-9,8
        1-4,6
        5-7,6,2
        9-2,4
        3-1
        8-3
    """.trimIndent()
    val graph = buildGraph(input)
    return graph
}

fun solvePart2Example() {
    val graph = readExample()
    val orientation = mapOf(
        Node(1) to Vector(11, 20),
        Node(2) to Vector(10, 22),
        Node(3) to Vector(12, 20),
    )
    graph.print()
}

fun solvePart2Actual() {
    val graph = readFile()
    val orientation = mapOf(
        Node(1) to Vector(47, 30),
        Node(2) to Vector(29, 59),
        Node(3) to Vector(56, 35),
    )
}

fun main() {
//    val graph = readExample()
    solvePart2Example()
//    val graph = readFile()
//    println(graph)
//    println(graph.getNodesByNumConnections())
//    println(graph.getCenteredNode())
}
