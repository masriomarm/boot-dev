# `CH1-L2`

Why Python?

Frankly, Python is not the best language for functional programming. Reasons include:

    No static typing.
    (Almost) everything is mutable.
    No tail call optimization.
    Side effects are common.
    Imperative and OOP styles abound in popular libraries.
    Purity is not enforced (and sometimes not even encouraged).
    Sum Types are hard to define.
    Pattern matching is weak at best.

So seriously, why are we using Python? One reason trumps all others: you already know Python. Python is a great choice for learning coding basics, OOP, Algorithms, and Data Structures, and the tradeoff of learning a new language at this point in the curriculum isn't worth it.

We can still cover the most important concepts of functional programming in Python, even if we have to jump through a hoop or two to do it. Functional programming is a paradigm of useful techniques for writing better code, and they apply to all languages, not just purely functional ones.

We also plan to release a "Functional Programming 2" course in a more functional language. Likely one of these: Haskell, OCaml or Elixir.


# `CH1-L1`

What Is Functional Programming?

Functional programming is a style (or "paradigm" if you're pretentious) of programming where we compose functions instead of mutating state (updating the value of variables).

    Functional programming is more about declaring what you want to happen, rather than how you want it to happen.
    Imperative (or procedural) programming declares both the what and the how.

Example of imperative code:

``` py
car = create_car()
car.add_gas(10)
car.clean_windows()
```

Example of functional code:

``` py
return clean_windows(add_gas(create_car()))
```

The important distinction is that in the functional example, we never change the value of the car variable, we just compose functions that return new values, with the outermost function, clean_windows in this case, returning the final result.
Doc2Doc

In this course, we're working on "Doc2Doc", a command line tool for converting documents from one format to another. If you're familiar with Pandoc, the idea is similar.
Assignment

Complete the stylize_title function. It should take a single string as input, and return a single string as output. The returned string should have both the title centered and a border added.

    Use the provided functions center_title and add_border.
    Center the title before adding the border.
    Do not create any variables.
    Use only 1 line of code in the function body.

