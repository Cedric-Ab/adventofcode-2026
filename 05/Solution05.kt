fun getPossibleCommands(input: String): List<Command> {
    return input.split(" ").map(Command::fromText)
}

fun getAllPossibleResults(commands: List<Command>): Collection<Int> {
    val possibleResults: MutableSet<Int> = HashSet()
    possibleResults.add(0)
    var currentSize: Int
    while (true) {
        currentSize = possibleResults.size
        possibleResults.addAll(
            possibleResults.parallelStream().flatMap {
                commands.parallelStream().map { command -> command.applyTrimmed(it) }
            }.toList()
        )
        if (possibleResults.size == currentSize) break
    }
    return possibleResults
}

fun getSumOfAll(input: String): Int {
    return getAllPossibleResults(getPossibleCommands(input))
        .distinct()
        .sum()
}

fun main() {
//    println(getSumOfAll("[9] [*9] [/2] [1->9] [oct] [bksp]"))
    println(getSumOfAll("[/3] [1->9] [oct] [*5] [2] [0->9] [3] [bksp] [*9]"))
}
