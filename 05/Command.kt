sealed interface Command {
    fun applyTrimmed(time: Int): Int {
        val applied = apply(time)
        return if (applied >= 10_000) {
            time
        } else {
            applied
        }
    }

    fun apply(time: Int): Int

    companion object {
        fun fromText(text: String): Command {
            val contents = text.trim('[', ']')
            return if (contents == "oct") {
                Octal
            } else if (contents == "bksp") {
                RightTrim
            } else if (contents.startsWith("*")) {
                Multiply(contents)
            } else if (contents.startsWith("/")) {
                Divide(contents)
            } else if (contents.contains("->")) {
                Replace(contents)
            } else {
                Append(contents)
            }
        }
    }

    data class Append(val value: Int) : Command {
        constructor(text: String) : this(text.toInt())

        override fun apply(time: Int): Int {
            return time * 10 + value
        }
    }

    data class Multiply(val value: Int) : Command {
        constructor(text: String) : this(text.drop(1).toInt())

        override fun apply(time: Int): Int {
            return time * value
        }
    }

    data class Divide(val value: Int) : Command {
        constructor(text: String) : this(text.drop(1).toInt())

        override fun apply(time: Int): Int {
            return time / value
        }
    }

    data class Replace(val target: Int, val replacement: Int) : Command {
        constructor(target: String) : this(target.split("->")[0].toInt(), target.split("->")[1].toInt())

        override fun apply(time: Int): Int {
            return time.toString()
                .replace(target.toString(), replacement.toString())
                .toInt()
        }
    }

    data object Octal : Command {
        override fun apply(time: Int): Int {
            if (time <= 0) {
                return 0
            }
            return time.toString(8).toInt()
        }
    }

    data object RightTrim : Command {
        override fun apply(time: Int): Int {
            if (time <= 0) {
                return 0
            }
            return time / 10
        }
    }
}
