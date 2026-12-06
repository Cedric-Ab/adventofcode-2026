data class Node(
    val id: Int,
    var position: Vector?,
) {
    constructor(id: Int) : this(id, null)
}
