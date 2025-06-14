# `CH1-L3`

Immutability

In FP, we strive to make data immutable. Once a value is created, it cannot be changed. Mutable data, on the other hand, can be changed after it's created.
Who Cares?

Immutable data is easier to think about and work with. When 10 different functions have access to the same variable, and you're debugging a problem with that variable, you have to consider the possibility that any of those functions could have changed the value.

When a variable is immutable, you can be sure that it hasn't changed since it was created. It's a helluva lot easier to work with.

Generally speaking, immutability means fewer bugs and more maintainable code.
Tuples vs. Lists

Tuples and lists are both ordered collections of values, but tuples are immutable and lists are mutable.

You can append to a list, but you can not append to a tuple. You can create a new copy of a tuple using values from an existing tuple, but you can't change the existing tuple.
Lists Are Mutable

``` py
ages = [16, 21, 30]
# 'ages' is being changed in place
ages.append(80)
# [16, 21, 30, 80]
```

Tuples Are Immutable

``` py
ages = (16, 21, 30)
more_ages = (80,) # note the comma! It's required for a single-element tuple
# 'all_ages' is a brand new tuple
all_ages = ages + more_ages
# (16, 21, 30, 80)
```

Assignment

The add_prefix function accepts 2 arguments:

    "document": a string
    "documents": the current tuple of strings

It should do 2 things:

    Add a prefix of X. to the beginning of the new document, where X is the next index in the tuple. (The first document should be 0. , next should be 1. , etc.)
    Return the documents tuple with the new document added to the end.

    Run the code to see the error. Whoever wrote this code assumed that documents is a list, but it's a tuple!
    Fix the bug. Instead of attempting to mutate the input tuple, create a brand new tuple with the new document added to the end and return that.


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

