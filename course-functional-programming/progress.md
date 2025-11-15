# `CH9-L6`

Sum Types Practice

Doc2Doc should be able to prepare and export a CSV file of whatever data you input. Comma-Separated Values are a ubiquitous text format that allows for information to be structured in a table. There is usually a header row, followed by data rows. Within rows, items are separated by commas.
Assignment

Complete the get_csv_status function. It should use a match case statement to select the correct response depending on the status of the export operation. Create functions to handle each operation as follows:

    PENDING: return a tuple with the string "Pending..." and the data converted from a list of lists of anything, to a list of lists of strings.
        Try to use nested map functions to convert the data items into strings.
        Remember to convert from a map object back into a list.
    PROCESSING: return a tuple with the string "Processing..." and the data converted from a list of lists of strings into one string in CSV format.
        For each list of strings, combine the strings with join with commas inbetween to form a row.
        For each row string, combine the strings with join with newlines "\n" inbetween to form a table.
    SUCCESS: return a tuple with the string "Success!" and simply return the data as is.
    FAILURE: return a tuple with the string "Unknown error, retrying..." and the data after it has been prepared and processed into a CSV string, by combining the steps for Pending and Processing.
    Any Other Status: raise an Exception with the string "unknown export status".

Tip

It's better if you try this challenge without using loops for practice, but you may use loops.

# `CH9-L5`

Match

Let's take another look at our example Enum from the previous lesson:

``` py
Color = Enum("Color", ["RED", "GREEN", "BLUE"])
```

Working With Enums

Python has a match statement that tends to be a lot cleaner than a series of if/else/elif statements when we're working with a fixed set of possible values (like a sum type, or more specifically an enum):

``` py
def get_hex(color):
    match color:
        case Color.RED:
            return "#FF0000"
        case Color.GREEN:
            return "#00FF00"
        case Color.BLUE:
            return "#0000FF"

        # default case
        # (invalid Color)
        case _:
            return "#FFFFFF"
```

If you have two values to match, you can use a tuple:

``` py
def get_hex(color, shade):
    match (color, shade):
        case (Color.RED, Shade.LIGHT):
            return "#FFAAAA"
        case (Color.RED, Shade.DARK):
            return "#AA0000"
        case (Color.GREEN, Shade.LIGHT):
            return "#AAFFAA"
        case (Color.GREEN, Shade.DARK):
            return "#00AA00"
        case (Color.BLUE, Shade.LIGHT):
            return "#AAAAFF"
        case (Color.BLUE, Shade.DARK):
            return "#0000AA"

        # default case
        # (invalid combination)
        case _:
            return "#FFFFFF"
```

The value we want to compare is set after the match keyword, which is then compared against different cases/patterns. If a match is found, the code in the block is executed.
Assignment

Complete the convert_format function. Using the enum DocFormat, it should support 3 types of conversions:

From MD to HTML:

Assume the content is a single h1 tag in markdown syntax - it's a single string representing a line. Replace the leading # with an <h1> and add a </h1> to the end.

``` py
# This is a heading -> <h1>This is a heading</h1>
```

From TXT to PDF:

Simply add a [PDF] tag to the beginning and end of the content. Notice the spaces between [PDF] tags and the content:

``` py
This is some text -> [PDF] This is some text [PDF]
```

From HTML to MD:

Replace any <h1> tags with # and remove any </h1> tags.

``` py
<h1>This is a heading</h1> -> # This is a heading
```

Any other conversion:

If the input format is invalid, raise an Exception with the string invalid type.

# `CH9-L2`

Enums

Doing the admittedly weird class and isinstance() thing works, but it turns out, there's a better way in some cases. If you're trying to represent a fixed set of values (but not store additional data within them) enums are the way to go.

Your browser does not support playing HTML5 video. You can instead. Here is a description of the content: enums-python

Let's say we have a Color variable that we want to restrict to only three possible values:

    RED
    GREEN
    BLUE

We could use a plain-old string to represent these values, but that's annoying because we have to remember all the "valid" values and defensively check for invalid ones all over our codebase. Instead, we can use an Enum:

``` py
from enum import Enum

Color = Enum('Color', ['RED', 'GREEN', 'BLUE'])
print(Color.RED)  # this works, prints 'Color.RED'
print(Color.TEAL) # this raises an exception
```

Now Color is a sum type! At least, as close as we can get in Python.

There are a few benefits:

    A "Color" can only be RED, GREEN, or BLUE. If you try to use Color.TEAL, Python raises an exception.
    There is a central place to see the "valid" values for a Color.
    Each "Color" has a "name" (e.g. Color.RED) and a "value" (e.g. 1). The value is an integer and is used under the hood instead of the name. Integers take up less memory than strings, which helps with performance.

Assignment

Create an Enum called Doctype with values:

    PDF
    TXT
    DOCX
    MD
    HTML

Tip

Don't forget to import the Enum class from the enum module!

# `CH9-L1`

Sum Types

Remember when I said, "Pure functions are my favorite part of functional programming"? Well, sum types are a close second.

A "sum" type is the opposite of a "product" type. This Python object is an example of a product type:

man.studies_finance = True
man.has_trust_fund = False

The total number of combinations a man can have is 4, the product of 2 * 2:
``` py
studies_finance 	has_trust_fund
True 	True
True 	False
False 	True
False 	False
```

If we add a third attribute, perhaps a has_blue_eyes boolean, the total number of possibilities multiplies again, to 8!
``` py
studies_finance 	has_trust_fund 	has_blue_eyes
True 	True 	True
True 	True 	False
True 	False 	True
True 	False 	False
False 	True 	True
False 	True 	False
False 	False 	True
False 	False 	False
```

But let's pretend that we live in a world where there are really only three types of people that our program cares about:

    Dateable
    Undateable
    Maybe dateable

We can reduce the number of cases our code needs to handle by using a (admittedly fake Pythonic) sum type with only 3 possible types:

``` py
class Person:
    def __init__(self, name):
        self.name = name

class Dateable(Person):
    pass

class MaybeDateable(Person):
    pass

class Undateable(Person):
    pass
```

Then we can use the isinstance built-in function to check if a Person is an instance of one of the subclasses. It's a clunky way to represent sum types, but hey, it's Python.

``` py
def respond_to_text(guy_at_bar):
    if isinstance(guy_at_bar, Dateable):
        return f"Hey {guy_at_bar.name}, I'd love to go out with you!"
    elif isinstance(guy_at_bar, MaybeDateable):
        return f"Hey {guy_at_bar.name}, I'm busy but let's hang out sometime later."
    elif isinstance(guy_at_bar, Undateable):
        return "Have you tried being rich?"
    else:
        raise ValueError("invalid person type")
```

Sum Types

As opposed to product types, which can have many (often infinite) combinations, sum types have a fixed number of possible values. To be clear: Python doesn't really support sum types. We have to use a workaround and invent our own little system and enforce it ourselves.
Assignment

Whenever a document is parsed by Doc2Doc, it can either succeed or fail. In functional programming, we often represent errors as data (e.g. the ParseError class) rather than by raiseing exceptions, because exceptions are side effects. (This isn't standard Python practice, but it's useful to understand from an FP perspective)

Complete the Parsed and ParseError subclasses.

    Parsed represents success. It should accept a doc_name string and a text string and save them as properties of the same name.
    ParseError represents failure. It should accept a doc_name string and an err string and save them as properties of the same name.

The test suite uses the isinstance function to see if an error occurred based on the class type.

# `CH8-L8`

Decorators Practice

You can stack decorators, and you can use currying with decorators.

``` py
def to_uppercase(func):
    def wrapper(document):
        return func(document.upper())

    return wrapper

def get_truncate(length):
    def truncate(func):
        def wrapper(document):
            return func(document[:length])

        return wrapper

    return truncate

@to_uppercase
@get_truncate(9) # currying
def print_input(input):
    print(input)

print_input("Keep Calm and Carry On")
# prints: "KEEP CALM"
```

Observe that to_uppercase wrapped get_truncate(9), and get_truncate(9) returned truncate which wrapped print_input, then print_input printed "KEEP CALM" from "Keep Calm and Carry On".

You might not know anything about HTML. That's fine. This challenge isn't about HTML directly. Just understand that it's a markup language like markdown. Certain characters are interpreted as part of HTML tags. In order to show these characters without interpreting them, they must be encoded as escape sequences. tldr: replace "<" with "&lt;".

Doc2Doc needs a feature that can take care of encoding such characters for you. This is particularly helpful if you want to show raw HTML on a vanilla HTML webpage. HTML even has a semantic <pre> tag for designating pre-formatted text.
Assignment

Complete the replacer function.

    It takes as input two strings, old and new, and returns a function, replace.
    replace takes an input function, decorated_func, and returns a wrapper function.
    wrapper takes as input a string text. It uses .replace() string method to replace instances of old with new in the text. Then it returns the result of passing the modified text to the decorated_func.
    Use a series of the replacer function to decorate tag_pre. Pass the following pairs of strings to these decorators to encode the escape sequences:
        Replace "&" with "&amp;"
        Replace "<" with "&lt;"
        Replace ">" with "&gt;"
        Replace '"' with "&quot;"
        Replace "'" with "&#x27;"


# `CH8-L5`

`lru_cache`

`lru_cache` from the `functools` module is an example of a decorator and an example of memoization.

`lru_cache` memoizes the inputs and outputs of the decorated function in a size-restricted dictionary. It speeds up repeated calls to a slow function with the same inputs. For instance, if the function reads from disc, makes network requests, or requires a lot of computation AND it is used repeatedly with the same inputs.

Here's an example from the Python documentation that perfectly illustrates how and why to use the `lru_cache` decorator:

from `functools` import `lru_cache`

``` py
@lru_cache()
def factorial_r(x):
    if x == 0:
        return 1
    else:
        return x * factorial_r(x - 1)

factorial_r(10) # no previously cached result, makes 11 recursive calls
# 3628800
factorial_r(5)  # just looks up cached value result
# 120
factorial_r(12) # makes two new recursive calls, the other 11 are cached
# 479001600
```

Since the factorial function is recursive and the inputs are sequential numbers, it's called repeatedly with the same inputs. Without the cache, the function would be called 30 times. With `lru_cache`, the function is only called 13 times. While you don't often need to compute factorials, this example ties together how to use a decorator and memoization and recursion.
Assignment

The creator of `Doc2Doc` is a huge fan of palindromes for some nerdy reason. Add a feature to check if a word is a palindrome.

    Import the lru_cache function from the functools module and use it to decorate the incomplete is_palindrome function.
    Complete the is_palindrome function. It takes as input a word string and returns True if the word is a palindrome (such as "racecar"), or False otherwise.

Try to use recursion. Check the outer characters first, then move inwards until you reach the base case or find the word is not a palindrome.

# `CH8-L4`

Decorators

The *args and **kwargs syntax is great for decorators that are intended to work on functions with different signatures.
Example

The log_call_count function below doesn't care about the number or type of the decorated function's (func_to_decorate) arguments. It just wants to count how many times the function is called. However, it still needs to pass any arguments through to the wrapped function.

``` py
def log_call_count(func_to_decorate):
    count = 0

    def wrapper(*args, **kwargs):
        nonlocal count
        count += 1
        print(f"Called {count} times")
        # The * and ** syntax unpacks the arguments
        # and passes them to the decorated function
        return func_to_decorate(*args, **kwargs)

    return wrapper
```

Assignment

Complete the markdown_to_text_decorator function. It can decorate a function with any number of string arguments, no matter if they're positional or keyword args. It will run the decorated function, but first strip out any Markdown heading symbols (see below for an explanation of Markdown headings).

It should return a wrapper function that takes *args and **kwargs. The wrapper should:

    Map the *args to a new list where each string is converted to plain text using convert_md_to_txt.
    Map the **kwargs to a new dictionary where each "value" is converted to plain text using convert_md_to_txt. The "key" should remain the same.
        Use the .items() dictionary method to pass a list of tuples of key-value pairs to map
        Create a function for map which changes the value of an item tuple with convert_md_to_txt
    Return the result of calling the decorated function with the new arguments.

Tips

    Take a look at the editor's formatters.py file tab to see what the formatter functions do. What arguments are they expecting? You can use * tuple unpacking and ** dictionary unpacking operators to pass variables as the correct arguments.
    The provided convert_md_to_txt function takes a string of Markdown text and returns a string of text with any "heading" symbols removed. For example:

Input 	Output
# This is a heading 	This is a heading
## This is also a heading 	This is also a heading
This is not a heading 	This is not a heading
* This is also not a heading 	* This is also not a heading

# `CH8-L3`

Args and Kwargs Practice

Doc2Doc should be extensible to allow for third-party plugins. These plugins will be configurable.
Assignment

Complete the configure_plugin_decorator function. It decorates a func that takes keyword arguments **kwargs, but the wrapper function it returns takes positional arguments *args. The arguments passed to the wrapper will be a series of tuples, each a key/value pair.

    Create a wrapper function that takes positional arguments *args:
        Within the wrapper function, convert the args into a dictionary with the dict function.
        Return the result of passing this dictionary into func as keyword arguments unpacked with the ** operator.
    Return the wrapper function.

``` py
plugin_config = configure_backups(("path", "~/duplicates"), ("prefix", "duplicate_"), ("extension", ".rtf"))

# plugin_config:
# {
#   "path": "~/duplicates",
#   "prefix": "duplicate_",
#   "extension": ".rtf",
# }
```

# `CH8-L2`

Args and Kwargs

In Python, *args and **kwargs allow a function to accept and deal with a variable number of arguments.

    *args collects positional arguments into a tuple
    **kwargs collects keyword (named) arguments into a dictionary

``` py
def print_arguments(*args, **kwargs):
    print(f"Positional arguments: {args}")
    print(f"Keyword arguments: {kwargs}")

print_arguments("hello", "world", a=1, b=2)
# Positional arguments: ('hello', 'world')
# Keyword arguments: {'a': 1, 'b': 2}
```

Positional Arguments

Positional arguments are the ones you're already familiar with, where the order of the arguments matters. Like this:

``` py
def sub(a, b):
    return a - b

# a=3, b=2
res = sub(3, 2)
# res = 1
```

Keyword Arguments

Keyword arguments are passed in by name. Order does not matter. Like this:

``` py
def sub(a, b):
    return a - b

res = sub(b=3, a=2)
# res = -1
res = sub(a=3, b=2)
# res = 1
```

A Note on Ordering

Any positional arguments must come before keyword arguments. This will not work:

``` py
sub(b=3, 2)
```

Assignment

At Doc2Doc, we need better internal debugging tools. Complete the args_logger function. It takes a variable number of positional and keyword arguments and prints them to the console.

    Print each positional argument sequentially using numbers and periods as the prefixes, starting with 1.. For example:

``` py
args_logger("what's", "up", "doc")
```

prints to the console:

1. what's
2. up
3. doc

    Print each keyword argument alphabetically by key using asterisks (*) as the prefix with a colon (:) in between. For example:

``` py
args_logger("hi", "there", age=17, date="July 4 1776")
```

prints to the console:

1. hi
2. there
* age: 17
* date: July 4 1776

Use the sorted() function to get the order right.
Tips

    Don't feel guilty about using loops.
    kwargs is a dictionary, not a list. My recommendation is to use the .items() method to get its key-value pairs as a list of tuples, then sort that list before printing.

# `CH8-L1`

Decorators

Remember function transformations where a (higher-order) function takes a function and returns a function with new behavior? Python decorators are just syntactic sugar around that.

Example:

``` py
def vowel_counter(func_to_decorate):
    vowel_count = 0
    def wrapper(doc):
        nonlocal vowel_count
        vowels = "aeiou"
        for char in doc:
            if char in vowels:
                vowel_count += 1
        print(f"Vowel count: {vowel_count}")
        return func_to_decorate(doc)
    return wrapper

@vowel_counter
def process_doc(doc):
    print(f"Document: {doc}")

process_doc("What")
# Vowel count: 1
# Document: What

process_doc("a wonderful")
# Vowel count: 5
# Document: a wonderful

process_doc("world")
# Vowel count: 6
# Document: world
```

The @vowel_counter line is "decorating" the process_doc function with the vowel_counter function. vowel_counter is called once when process_doc is defined with the @ syntax, but the wrapper function that it returns is called every time process_doc is called. That's why vowel_count is preserved and printed after each time.
It's Just Syntactic Sugar

Python decorators are just another (sometimes simpler) way of writing a higher-order function. These two pieces of code are identical:
With Decorator

``` py
@vowel_counter
def process_doc(doc):
    print(f"Document: {doc}")

process_doc("Something wicked this way comes")
```

Without Decorator

``` py
def process_doc(doc):
    print(f"Document: {doc}")

process_doc = vowel_counter(process_doc)
process_doc("Something wicked this way comes")
```

Assignment

The provided file_type_aggregator function is intended to decorate other functions. It assumes that the function it decorates has exactly 2 positional arguments.

Create a process_doc function that's decorated by file_type_aggregator. It should return the following string:

``` py
f"Processing doc: '{doc}'. File Type: {file_type}"
```

Where doc and file_type are its positional arguments. (See line 11 for where it's being called)

# `CH7-L6`

Currying Practice

Doc2Doc should include a feature for image resizing, allowing users to adjust image dimensions to specified ranges. This ensures that images in documents fit and aren't freakishly large or hilariously small.
Assignment

Complete the new_resizer function using currying. It should make sure the image dimensions are never smaller than the minimum width and height, or larger than the maximum width and height specified.

    The new_resizer function takes integer inputs max_width and max_height and returns an inner function.
    The inner function should take optional integer inputs min_width and min_height — with default values 0 — and return an innermost function.
        If min_width is more than max_width or min_height is more than max_height, raise an exception "minimum size cannot exceed maximum size".
    The innermost function should take two integer inputs width and height and return two integers.
        Use the built-in min and max functions to reduce or increase the width and height as needed, then return the new width and new height.

Example

If our new_resizer function returns a set_min_size function, and set_min_size returns a resize_image function, we would use it like this:

``` py
# Step 1: Create the resizer with maximum dimensions
set_min_size = new_resizer(800, 600)

# Step 2: Set the minimum dimensions
resize_image = set_min_size(200, 100)

# Step 3: Resize the image
new_width, new_height = resize_image(1000, 500)

# Step 4: Output the result
print(new_width, new_height)  # Output: 800, 500

# With currying syntax
print(new_resizer(800, 600)(200, 100)(1000, 500))  # Output: (800, 500)
```

# `CH7-L5`

Currying Practice

Markdown makes displaying images as simple as possible. To add an image to a markdown document, just use this syntax:

![alt text](url "title")

    alt text a brief description for screen readers and web scrapers. Required for accessibility.
    url url or relative path to image.
    title shown on mouse hover. Optional.

Assignment

Doc2Doc makes using markdown a breeze. This includes adding images to markdown documents.

Complete the create_markdown_image function using currying. It takes a string input, alt_text.

    Enclose the alt_text in square brackets prefixed with an exclamation point ![alt_text].
    Define an inner function that also takes a string input, url:
        The inner function should first escape any parentheses in the URL by replacing them with encoded sequences.
            Use the .replace() string method to change any opening parenthesis ( into %28.
            Do the same to change any closing parenthesis ) into %29.
        Enclose the url with parentheses (url).
        Add the enclosed url to the end of the enclosed alt_text: ![alt_text](url)
        Define the innermost function. It should take an optional string input for the title.
            If a title is passed:
                Enclose it in double quotes.
                Then add the quoted title to the image syntax by first removing the closing parenthesis ) from the end of the image syntax.
                Add a space and the quoted title with a closing parenthesis ) to the end of the image syntax: ![alt_text](url "title")
            Return the finished image syntax.
        Return the innermost function
    Return the inner function

# `CH7-L4`

Currying Practice

Remember, currying is when we take a function that accepts multiple arguments:

``` py
final_volume = box_volume(3, 4, 5)
print(final_volume)
# 60
```

And convert it into a series of functions that each accept a single argument:

``` py
final_volume = box_volume(3)(4)(5)
print(final_volume)
# 60
```

    box_volume(3) returns a new function that accepts a single integer and returns a new function
    box_volume(3)(4) returns another new function that accepts a single integer and returns a new function
    box_volume(3)(4)(5) returns the final result

Here's another way of calling it, where each function is stored in a variable before being called:

``` py
with_length_3 = box_volume(3)
with_len_3_width_4 = with_length_3(4)
final_volume = with_len_3_width_4(5)
print(final_volume)
# 60
```

Here are the function definitions:

``` py
def box_volume(length):
  def box_volume_with_len(width):
    def box_volume_with_len_width(height):
      return length * width * height
    return box_volume_with_len_width
  return box_volume_with_len
```

Assignment

Doc2Doc needs to be able to find the number of lines in a document that contain a specific sequence of characters. For example, given the following document:

``` py
aaaa
bbbb
ccdd
aabb
```

How many lines contain the sequence "aa"? The answer is 2: "aaaa" and "aabb".

Complete the lines_with_sequence function. It should return a series of curried functions so it can be called like this:

``` py
num_lines = lines_with_sequence(char)(length)(doc)
```

The "sequence" is generated by the first with_char that has been provided for you. It works like this:
Character 	Length 	Sequence
"a" 	3 	"aaa"
"b" 	2 	"bb"
"*" 	4 	"****"

You need to define and return a second curried function. I called mine with_length. It should accept the final parameter, a doc string, and return the number of lines that contain the sequence.

    Define the with_length function inside the with_char function, it should accept a doc.
    Split the doc into lines.
    Use a loop (or if you're feeling fancy, import and use reduce) to count the number of lines that contain the sequence in them.
    Return the count from the with_length function.
    Return the with_length function from the with_char function.

# `CH7-L2`

Why Curry?

It's fairly obvious that:

``` py
def sum(a, b):
  return a + b
```

is simpler than:

``` py
def sum(a):
  def inner_sum(b):
    return a + b
  return inner_sum
```

So why would we ever want to do the more complicated thing? Well, currying is often used to change a function's signature to make it conform to a specific shape. For example:

``` py
def colorize(converter, doc):
  # ...
  converter(doc)
  # ...
```

The colorize function accepts a function called converter as input, and at some point during its execution, it calls converter with a single argument. That means that it expects converter to accept exactly one argument. So, if I have a conversion function like this:

``` py
def markdown_to_html(doc, asterisk_style):
  # ...
```

I can't pass markdown_to_html to colorize because markdown_to_html wants two arguments. To solve this problem, I can curry markdown_to_html into a function that takes a single argument:

``` py
def markdown_to_html(asterisk_style):
  def asterisk_md_to_html(doc):
    # do stuff with doc and asterisk_style...

  return asterisk_md_to_html

markdown_to_html_italic = markdown_to_html('italic')
colorize(markdown_to_html_italic, doc)
```


# `CH7-L1`

Currying

Function currying is a specific kind of function transformation where we translate a single function that accepts multiple arguments into multiple functions that each accept a single argument.

This is a "normal" 3-argument function:

``` py
box_volume(3, 4, 5)
```

This is a "curried" series of functions that does the same thing:

``` py
box_volume(3)(4)(5)
```

Here's another example that includes the implementations:

``` py
def sum(a, b):
  return a + b

print(sum(1, 2))
# prints 3
```

And the same thing curried:

``` py
def sum(a):
  def inner_sum(b):
    return a + b
  return inner_sum

print(sum(1)(2))
# prints 3
```

The sum function only takes a single input, a. It returns a new function that takes a single input, b. This new function when called with a value for b will return the sum of a and b. We'll talk later about why this is useful.
Assignment

In Doc2Doc, for some types of text files, we need to transform the font size of the text when rendering it onscreen.

Fix the converted_font_size function. We are using a 3rd party code library that expects our function to be a curried series of functions that each take a single argument.

    converted_font_size should just take a single argument, font_size and return a function that takes a single argument, doc_type. That function should return the font_size multiplied by the appropriate value for the given doc_type.

Tip

You can always Reset the code to see the proper font_size multipliers if you accidentally change them.

# `CH6-L5`

Closure Practice

Doc2Doc should be able to add css styling to an html file. CSS uses selectors to identify the html element to add the style property. Essentially, styles are a chain of keys and values.

Complete the css_styles function. It accepts a nested dictionary as input, initial_styles, and returns a function, add_style.

    Copies initial_styles to avoid modifying the original dictionary.
    Returns an add_style function that:
        Takes three string arguments: selector, property, and value. selector is a key in the initial_styles dictionary and its value should be a dictionary.
        Checks if the selector exists in the dictionary. If not, creates a new dictionary for the selector value.
        Then adds or updates the property with the given value for the selector.
        Returns the updated dictionary.

For example:

``` py
initial_styles = {
    "body": {
        "background-color": "white",
        "color": "black"
    },
    "h1": {
        "font-size": "16px",
        "padding": "10px"
    }
}

add_style = css_styles(initial_styles)

new_styles = add_style("p", "color", "grey")
# {
#    "body": {
#        "background-color": "white",
#        "color": "black"
#    },
#    "h1": {
#        "font-size": "16px",
#        "padding": "10px"
#    },
#    "p": {
#        "color": "grey",
#    }
# }
```

# `CH6-L4`

Closure Practice

Remember, a closure is a function that retains the state of its environment. That makes it useful for tracking data as it changes over time, but it can come at the cost of understandability.

When not to use the nonlocal keyword: when the variable is mutable (such as a list, dictionary or set), and you are modifying its contents rather than reassigning the variable. You only need the nonlocal keyword if you are reassigning a variable instead of modifying its contents (which you must do to change immutable values such as strings and integers).

Let's try a closure without the nonlocal keyword.
Assignment

Complete the new_collection function. It takes as input:

    initial_docs: a list of strings.

It returns a function that:

    Accepts a string
    Closes over a copy of initial_docs.
    Appends the input to the closed-over list
    Returns the updated list.

Do not modify the original initial_docs list!
Example Usage

``` py
new_collection = new_collection(["doc1", "doc2", "doc3"])
print(new_collection("doc4"))
# ['doc1', 'doc2', 'doc3', 'doc4']
print(new_collection("doc5"))
# ['doc1', 'doc2', 'doc3', 'doc4', 'doc5']
```

# `CH6-L1`

Closures

A closure is a function that references variables from outside its own function body. The function definition and its environment are bundled together into a single entity.

Put simply, a closure is just a function that keeps track of some values from the place where it was defined, no matter where it is executed later on.
Example

The concatter() function returns a function called doc_builder (yay higher-order functions!) that has a reference to an enclosed doc value.

``` py
def concatter():
	doc = ""
	def doc_builder(word):
		# "nonlocal" tells Python to use the 'doc'
		# variable from the enclosing scope
		nonlocal doc
		doc += word + " "
		return doc
	return doc_builder

# save the returned 'doc_builder' function
# to the new function 'harry_potter_aggregator'
harry_potter_aggregator = concatter()
harry_potter_aggregator("Mr.")
harry_potter_aggregator("and")
harry_potter_aggregator("Mrs.")
harry_potter_aggregator("Dursley")
harry_potter_aggregator("of")
harry_potter_aggregator("number")
harry_potter_aggregator("four,")
harry_potter_aggregator("Privet")

print(harry_potter_aggregator("Drive"))
# Mr. and Mrs. Dursley of number four, Privet Drive
```

When concatter() is called, it creates a new "stateful" function that remembers the value of its internal doc variable. Each successive call to harry_potter_aggregator appends to that same doc.

nonlocal

Python has a keyword called nonlocal that's required to modify a variable from an enclosing scope. Most programming languages don't require this keyword, but Python does.
Assignment

Doc2Doc keeps track of how many words are in a collection of documents.

    Complete the word_count_aggregator function.
        It should return a function that calculates the number of words in its input (doc, a string).
        It should then add that number to an enclosed count value and return the new count.

In other words, it keeps a running total of the count variable within a closure.
Tip

I used .split() to count the number of words in the doc string.

# `CH5-L7`

Function Transformations Practice

In `Doc2Doc`, users are asking for a filtering feature. They want a command that has dynamic options so that they can work as quickly as possible.
Assignment

Complete the `get_filter_cmd` function. It takes two functions as input, `filter_one` and `filter_two`, and returns a function, `filter_cmd`.

`filter_cmd` should take as input two strings: content and option.

    Set the default value of the option argument to --one.
    Complete filter_cmd so that it filters and returns the content according to the input option.
        If --one, use filter_one
        If --two, use filter_two
        If --three, use filter_one first, then use filter_two
        If another option is passed, raise an exception, "invalid option"

# `CH5-L5`

Why Transform?

You might be wondering:

    "When would I use function transformations in the real world?"
    "Isn't it simpler to just define functions at the top level of the code, and call them as needed?"

Good questions. To be clear, we don't just transform functions at runtime for the fun of it! We only use advanced techniques like function transformations when they make our code simpler than it would otherwise be.
Code Reusability

Creating variations of the same function dynamically can make it a lot easier to share common functionality. Take a look at this formatter function. It accepts a "pattern" and returns a new function that formats text according to that pattern:

``` py
def formatter(pattern):
    def inner_func(text):
        result = ""
        i = 0
        while i < len(pattern):
            if pattern[i:i+2] == '{}':
                result += text
                i += 2
            else:
                result += pattern[i]
                i += 1
        return result
    return inner_func
```

Now we can create new formatters easily:

``` py
bold_formatter = formatter("**{}**")
italic_formatter = formatter("*{}*")
bullet_point_formatter = formatter("* {}")
```

And use them like this:

``` py
print(bold_formatter("Hello"))
# **Hello**
print(italic_formatter("Hello"))
# *Hello*
print(bullet_point_formatter("Hello"))
# * Hello
```

Closures

90% of the time, when I use function transformations, it's because I want to create a closure. We'll talk about closures in the next chapter!

# `CH5-L4`

More Transformations

Here's some example code for you to reference as you work through the assignment:

``` py
def multiply(x, y):
    return x * y

def add(x, y):
    return x + y

def self_math(math_func):
    def inner_func(x):
        return math_func(x, x)
    return inner_func

square_func = self_math(multiply)
double_func = self_math(add)

print(square_func(5))
# prints 25

print(double_func(5))
# prints 10
```

Assignment

Complete the doc_format_checker_and_converter function.

It takes a conversion_function and a list of valid_formats as parameters. It should return a new function that takes two parameters of its own:

    filename: The name of the file to be converted
    content: The content (body text) of the file to be converted

    If the file extension of the filename is in the valid_formats list, then it should return the result of calling the conversion_function on the content.
    Otherwise, it should raise a ValueError with the message invalid file format.

Tip

I used the .split() method on the filename to get the file extension. You can use the in keyword to check if a value is in a list.

The capitalize_content and reverse_content are "conversion functions" that will be passed into our doc_format_checker_and_converter function by the tests.

# `CH5-1`

Function Transformations

"Function transformation" is just a more concise way to describe a specific type of higher order function. It's when a function takes a function (or functions) as input and returns a new function. Let's look at an example:

higher order function

``` py
def multiply(x, y):
    return x * y

def add(x, y):
    return x + y

# self_math is a higher order function
# input: a function that takes two arguments and returns a value
# output: a new function that takes one argument and returns a value
def self_math(math_func):
    def inner_func(x):
        return math_func(x, x)
    return inner_func

square_func = self_math(multiply)
double_func = self_math(add)

print(square_func(5))
# prints 25

print(double_func(5))
# prints 10
```

The self_math function takes a function that operates on two different parameters (e.g. multiply or add) and returns a new function that operates on one parameter twice (e.g. square or double).
Assignment

Doc2Doc needs a good logging system so that users and developers alike can see what's going on under the hood. Complete the get_logger function.

It takes a formatter function as a parameter and returns a new function. Steps:

    Define a new function, logger, inside get_logger (see self_math above as an example). It accepts two strings. You can just name them first and second if you like.
    The logger function should not return anything. It should simply print the result of calling the given formatter function with the first and second strings as arguments.
    Return the new logger function for the test suite to use.

Tip

The colon_delimit and dash_delimit functions are "formatters" that will be passed into our get_logger function by the tests. You don't need to touch them, but it's important to understand that when you call formatter() in the get_logger function, you're calling one of these functions.

# `CH4-15`

Recursion Practice

In Doc2Doc, we might have documents nested inside other documents, forming a kind of tree. You know how crazy .docx files can get...

Anyways, we want to find out how deeply nested a given document is.
Assignment

Complete the count_nested_levels function.

    Loop over document_ids in the nested_documents dictionary
        If the current document_id matches the target_document_id, return its level of nesting
        If the target_document_id is not found, recursively call count_nested_levels on the current document_id and increment the level
        If the recursive call found the target_document_id's level, return it
    If the target_document_id doesn't exist, the function should return -1

Example

In this dictionary, the document with id 3 is nested 2 levels deep. Document 2 is nested 1 level deep.

``` py
{
    1: {
        3: {}
    },
    2: {}
}
```

# `CH4-14`

Recursion Practice

In Doc2Doc, we have a search function to find the longest word in a document.
Assignment

Complete the find_longest_word function without a loop. It accepts string inputs, document, and optional longest_word, which is the current longest word and defaults to an empty string.

    Check if the first word is longer than the current longest_word, then recur for the rest of the document.
        Words with equal length to longest_word should be skipped.
    Ensure there are no potential index errors.

Assume that a "word" means a series of any consecutive non-whitespace characters. For example, find_longest_word("How are you?") should return the string "you?".

You can use .split with maxsplit=1.
That will split a string into a list of [first_word, rest_of_string]

# `CH4-12`

Recursion on a Tree

Recursion is often used in "tree-like" structures. For example:

    Nested dictionaries
    File systems
    HTML documents
    JSON objects

That's because trees can have unknown depth. It's hard to write a series of loops because you don't know how many levels deep the tree goes.

``` py
for entry_i in directory:
    if entry_i.is_dir:
        for entry_j in entry_i:
            if entry_j.is_dir:
                for entry_k in entry_j:
                    ...
```

Assignment

You're responsible for a module in Doc2Doc that can scan a file system (represented in our code as nested dictionaries) and create a list of the filenames.

Complete the recursive list_files function. It accepts two arguments:

    parent_directory: A dictionary of dictionaries representing the current directory. A child directory's value is a dictionary and a file's value is None.
    current_filepath: A string representing the current path (e.g. /dir1/dir2/filename.txt)

It should return a list of all filepaths in the parent_directory.
Steps

    Create an empty list to store the file paths.
    Use a for-loop to iterate through the keys of the parent_directory dictionary:
        Use the key to create a new file path by concatenating a slash / and the key to the end of the current_filepath.
        If the value is None, the key is a filename. .append() the new file path to the list of file paths.
        Otherwise, the value is a child directory dictionary. Recursively call list_files with the child directory dictionary and the new file path.
        Use .extend() to add the results of the recursive call to the list of file paths.
    Return the list of file paths.

Example parent_directory:

``` py
{
    "Documents": {
        "Proposal.docx": None,
        "Receipts": {
            "January": {
                "receipt1.txt": None,
                "receipt2.txt": None
            },
            "February": {
                "receipt3.txt": None
            }
        }
    },
}
```

Resulting list of file paths:

``` py
[
    "/Documents/Proposal.docx",
    "/Documents/Receipts/January/receipt1.txt",
    "/Documents/Receipts/January/receipt2.txt",
    "/Documents/Receipts/February/receipt3.txt"
]
```

Tips

    What's the base case? It looks a bit different than before, but it's just when a nested node's value is None because in that case we don't have any more directories to explore.
    You might be wondering why we used a loop! Loops are nice when we know how many times we need to iterate (the number of keys in the dictionary). Recursion is nice when we don't know how many times we need to iterate (the number of nested dictionaries).
    Use .extend() to add a list's items to another list:

``` py
items = ["six-string lute", "petrified dragon egg", "the only ring"]
items.extend(["philospher's stone", "invisibility cloak", "moistened scimitar"])
# ["six-string lute", "petrified dragon egg", "the only ring", "philospher's stone", "invisibility cloak", "moistened scimitar"]
```

# `CH4-L9`

Recursion Review

Recursion is so dang useful with tree-like structures because we don't always know how deep they're nested. Stop and think about how you would write nested loops to traverse a tree of arbitrary depth... it's not easy, is it?

``` py
for item in tree:
    for nested_item in item:
        for nested_nested_item in nested_item:
            for nested_nested_nested_item in nested_nested_item:
                # ... WHEN DOES IT END???
```

I most often use recursion on tree-like problems (file systems, nested dictionaries, etc). If I'm just iterating over a one-dimensional list then a loop (gasp...) is typically simpler, even if it's not as "pure" in the academic sense.

Remember: The rules of functional programming are just philosophies to help you write better code, but it's not always the right tool for the job. The same goes for any programming paradigm.

# `CH4-L8`

Nested Sum

Recursion is hard for all new developers. If you're struggling, that's okay! Take your time. That's why we're doing a few extra practice problems.
Assignment

In Doc2Doc, users can process files or entire directories. We need to know the total size of those files and directories (measured in bytes).

Due to the nested nature of directories, we represent a root directory as a list of lists. Each list represents a directory, and each number represents the size of a file in that directory. For example, here's a directory that contains 2 files at the root level, then a nested directory with its own two files:

``` py
root = [
    1,
    2,
    [3, 4]
]
print(sum_nested_list(root))
# 10
```

Here's a more complex example:

```
root
├── scripts.txt (5 bytes)
├── characters (dir)
│   ├── zuko.txt (6 bytes)
│   └── aang.txt (7 bytes)
└── seasons (dir)
    ├── season1 (dir)
    │   ├── the_avatar_returns.docx (8 bytes)
    │   └── the_southern_air_temple.docx (9 bytes)
    └── season2_notes.txt (10 bytes)
```

Which would be represented as:

``` py
root = [
    5,
    [6, 7],
    [[8, 9], 10]
]
print(sum_nested_list(root))
# 45
```

Complete the sum_nested_list function. It takes a nested list of integers as input and should return the total size of all files in the list. It's a recursive function.

Here's some pseudocode to help you get started:

    Create an integer variable to keep track of the total size.
    For each item in the list (use a loop here):
        If the item is an integer, add it to the total size.
        If the item is a list, use a recursive call to sum_nested_list to get the size of that list. Add that size to the total size.
    Return the total size when you're done iterating.

Tips

You can use loops with recursion. While functional programming avoids loops, recursion can be used outside functional programming.

You can use the built-in isinstance function to check if an item is an integer or a list:

``` py
isinstance(5, list)
# False
isinstance([5, 6], list)
# True
```

# `CH4-L4`

Zipmap

Let's practice another simple recursive function.

You may not understand recursion just yet, but by following the instructions, you will begin to grasp the fundamentals.
Assignment

Within Doc2Doc we need to map certain properties from one document to properties of another document. Complete the recursive zipmap function.

It takes two lists as input and returns a dictionary where the first list provides the keys and the second list provides the values.

Example usage:

``` py
zipped = zipmap(
    ["Avatar: The Last Airbender", "Avatar (in Papyrus font)", "The Last Airbender (Live Action)"],
    [9.9, 6.1, 2.1]
)

print(zipped)
# {
#   'Avatar: The Last Airbender': 9.9,
#   'Avatar (in Papyrus font)': 6.1,
#   'The Last Airbender (Live Action)': 2.1,
# }
```

Here's the pseudocode:

    If either the keys or values list is empty, return an empty dictionary (base case). This takes care of creating a dictionary.
    Recursively call zipmap on all but the first elements from keys and values
    Add the first element of keys to the resulting dictionary, and set its value to the first element in values
    Return the updated dictionary


# `CH4-L1`

Recursion

Recursion is a famously tricky concept to grasp, but it's honestly quite simple - don't let it intimidate you! A recursive function is just a function that calls itself!

    Recursion is the process of defining something in terms of itself.

Your browser does not support playing HTML5 video. You can instead. Here is a description of the content: Recursion-explained

Example of Recursion

If you thought loops were the only way to iterate over a list, you were wrong! Recursion is fundamental to functional programming because it's how we iterate over lists while avoiding stateful loops. Take a look at this function that sums the numbers in a list:

``` py
def sum_nums(nums):
    if len(nums) == 0:
        return 0
    return nums[0] + sum_nums(nums[1:])

print(sum_nums([1, 2, 3, 4, 5]))
# 15
```

Don't break your brain on the example above! Let's break it down step by step:
1. Solve a Small Problem

Our goal is to sum all the numbers in a list, but we're not allowed to loop. So, we start by solving the smallest possible problem: summing the first number in the list with the rest of the list:

``` py
return nums[0] + sum_nums(nums[1:])
```

2. Recurse

So, what actually happens when we call `sum_nums(nums[1:])`? Well, we're just calling `sum_nums` with a smaller list! In the first call, the `nums` input was `[1, 2, 3, 4, 5]`, but in the next call it's just `[2, 3, 4, 5]`. We just keep calling `sum_nums` with smaller and smaller lists.
3. The Base Case

So what happens when we get to the "end"? `sum_nums(nums[1:])` is called, but `nums[1:]` is an empty list because we ran out of numbers. We need to write a base case to stop the madness.

``` py
if len(nums) == 0:
    return 0
```

The "base case" of a recursive function is the part of the function that does not call itself.
Assignment

Doc2Doc can automatically generate various layouts for a page. There are a lot of possible layouts, so we need a factorial function to calculate the total number of possible layouts.

Complete the factorial_r function. It should recursively calculate the factorial of a number.

A factorial is the product of all positive integers less than or equal to a number. For example, 5! (read: "five factorial") is 5 * 4 * 3 * 2 * 1, which is 120.
Tips

    What's a small problem you can solve first?
    How can you go from the "first" value of x to the "next" value of x, all the way down to the "last" value of x?
    What's the base case that should stop the recursion?
    Since 0! is an empty product, what should an input of 0 return?


# `CH3-L16`

Pure Functions Practice

Datetimes are infamously a pain in the neck for programming. The least of the list of problems are the order of the year, month and day of a calendar date. Some countries use day-month-year format, others use year-month-day. Some insane countries use month-day-year because they want everyone else to be miserable.
Assignment

Fix the sort_dates function. It takes as input a list of dates in "MONTH-DAY-YEAR" format and returns a list of the dates sorted in ascending order.
Tips

The built-in sorted function might work better here than the .sort() list method. Create a function to transform the dates to make them easier to compare with the sorted function.

Pay attention to the expected date order. Is it ordered by day, month, or year?

The sorted function accepts a second optional parameter. This parameter is a function that will be called on each iteration.

# `CH3-L13`

Referential Transparency

Pure functions are always referentially transparent.

"Referential transparency" is a fancy way of saying that a function call can be replaced by its would-be return value because it's the same every time. Referentially transparent functions can be safely memoized. For example `add(2, 3)` can be smartly replaced by the value 5.

The great thing about pure functions is that they can always be safely memoized. Impure functions can't be because they might do something in addition to returning a static value, or they might return different values given the same arguments.
Should I Always Memoize?

No! Memoization is a tradeoff between memory and speed. If your function is fast to execute, it's probably not worth memoizing, because the amount of RAM (memory) your program will need to store the results will go way up.

It's also a bunch of extra code to write, so you should only do it if you have a good reason to.

# `CH3-L12`

Memoization

At its core, memoization is just caching (storing a copy of) the result of a computation so that we don't have to compute it again in the future.

For example, take this simple function:

``` py
def add(x, y):
    return x + y
```

A call to add(5, 7) will always evaluate to 12. So, if you think about it, once we know that add(5, 7) can be replaced with 12, we can just store the value 12 somewhere in memory so that we don't have to do the addition operation again in the future. Then, if we need to add(5, 7) again, we can just look up the value 12 instead of doing a (potentially expensive) CPU operation.

The slower and more complex the function, the more memoization can help speed things up.

It's pronounced "memOization", not "memORization". This confused me for quite a while in college, I thought my professor just didn't speak goodly...
Assignment

Counting the words in a document can be slow, so we want to memoize it.

Complete the word_count_memo function. It takes two inputs:

    A document string.
    A memos dictionary. The keys are full document strings, and the values are the word count of the document.

It should return two values:

    The word count of the given document
    An updated memos dictionary.

Here are the steps to follow:

    Create a .copy() of the memos dictionary.
    If the document is in the memos dictionary, just return the associated word count and the memos copy. No need to recompute the word count.
    Otherwise, use the provided word_count function to count the words in the given document.
    Store the word count in the memos copy.
    return the word count and the updated memos copy.


# `CH3-L11`

No-Op

A no-op is an operation that does... nothing.

If a function doesn't return anything, it's probably impure. If it doesn't return anything, the only reason for it to exist is to perform a side effect.
Example No-Op

This function performs a useless computation because it doesn't return anything or perform a side-effect. It's a no-op.

``` py
def square(x):
    x * x
```

Example Side-Effect

This function performs a side effect. It changes the value of the y variable that is outside of its scope. It's impure.

``` py
y = 5
def add_to_y(x):
    global y
    y += x

add_to_y(3)
# y = 8
```

The global keyword just tells Python to allow modification of the outer-scoped y variable.
`print()`

Even the print() function (technically) has an impure side effect! It doesn't return anything, but it does print text to the console, which is a form of i/o.
Assignment

Complete the remove_emphasis, remove_emphasis_from_line, and remove_emphasis_from_word functions.

remove_emphasis is the parent function. It takes a full document with any number of lines and removes any amount of * characters that are at the start or end of a word. (Emphasis in markdown)

For example, this:

I *love* markdown.
I **really love** markdown.
I ***really really love*** markdown

Should become:

I love markdown.
I really love markdown.
I really really love markdown

Write the helper functions, they will make the remove_emphasis function much easier to write:

    The remove_emphasis_from_word function should remove emphasis from a single word.
    The remove_emphasis_from_line function should split a given line into words and use the function we just created to remove emphasis from each word.

Don't forget to handle newline characters (\n) appropriately at the end of lines.
Tips

For the sake of practice, try it without the .replace() string method. I used some of these built-ins:

    str.split
    str.strip
    map
    join


# `CH3-L9`

Should I I/O?

A program that doesn't do any i/o is pretty useless. What's the point of computing something if you can't see the results?

fp meme

In functional programming, i/o is viewed as dirty but necessary. We know we can't eliminate i/o from our code, so we just contain it as much as possible. There should be a clear place in your project that does nasty i/o stuff, and the rest of your code can be pure.

For example, a Python program might:

    Read a file from the hard drive as the program starts
    Run a bunch of pure functions to analyze the data
    Write the results of the analysis to a file on the hard drive at the end

io

# `CH3-L8`

Input and Output

xkcd "side effects"

Comic by xkcd.

The term "i/o" stands for input/output. In the context of writing programs, i/o refers to anything in our code that interacts with the "outside world". "Outside world" just means anything that's not stored in our application's memory (like variables).
Examples of I/O

    Reading from or writing to a file on the hard drive
    Accessing the internet
    Reading from or writing to a database
    Even simply printing to the console is considered i/o!

All i/o is a form of "side effect".
Assignment

In Doc2Doc, we frequently need to change the casing of some text. For example:
TitleCase

    Every Day Once A Day Give Yourself A Present

LowerCase

    every day once a day give yourself a present

UpperCase

    EVERY DAY ONCE A DAY GIVE YOURSELF A PRESENT

There is an issue in the convert_case function, our test suite can't test its behavior because it's printing to the console (eww... a side-effect) instead of returning a value. Fix the function so that it returns the correct value instead of printing it.

# `CH3-L6`

Pass by Reference Impurity

Because certain types in Python are passed by reference, we can mutate values that we didn't intend to. This is a form of function impurity.

Remember, a pure function should have no side effects. It shouldn't modify anything outside of its scope, including its inputs. It should return new copies of inputs instead of changing them.
Pure Function

``` py
def remove_format(default_formats, old_format):
    new_formats = default_formats.copy()
    new_formats[old_format] = False
    return new_formats
```

Impure Function

``` py
def remove_format(default_formats, old_format):
    default_formats[old_format] = False
    return default_formats
```

Why Do We Care?

One of the biggest differences between good and great developers is how often they incorporate pure functions into their code. Pure functions are easier to read, easier to reason about, easier to test, and easier to combine. Even if you're working in an imperative language like Python, you can (and should) write pure functions whenever reasonable.

There's nothing worse than trying to debug a program where the order of function calls needs to be juuuuust right because they all read and modify the same global variable.

# `CH3-L5`

Reference vs. Value

When you pass a value into a function as an argument, one of two things can happen:

    It's passed by reference: The function has access to the original value and can change it
    It's passed by value: The function only has access to a copy. Changes to the copy within the function don't affect the original

There is a bit more nuance, but this explanation mostly works.

These types are passed by reference:

    Lists
    Dictionaries
    Sets

These types are passed by value:

    Integers
    Floats
    Strings
    Booleans
    Tuples

Most collection types are passed by reference (except for tuples) and most primitive types are passed by value.
Example of Pass by Reference (Mutable)

``` py
def modify_list(inner_lst):
    inner_lst.append(4)
    # the original "outer_lst" is updated
    # because inner_lst is a reference to the original

outer_lst = [1, 2, 3]
modify_list(outer_lst)
# outer_lst = [1, 2, 3, 4]
```

Example of Pass by Value (Immutable)

``` py
def attempt_to_modify(inner_num):
    inner_num += 1
    # the original "outer_num" is not updated
    # because inner_num is a copy of the original

outer_num = 1
attempt_to_modify(outer_num)
# outer_num = 1
```

Assignment

We have a way for Doc2Doc users to set their supported formats in their settings. In memory, we store those settings as a simple dictionary:

settings = {
    "docx": True,
    "pdf": True,
    "txt": False
}

Unfortunately, there is a bug in our code! When a new format is added or removed, it not only updates the new dictionary, but it changes the defaults themselves! That's not good. We want to create a new dictionary with the updates, not change the original.

Fix the bug by making add_format and remove_format pure functions that don't mutate their inputs.
Tip

Simply assigning a new variable to an existing dictionary doesn't copy that dictionary, it points to the same dictionary. Instead use the .copy() method to create a new copy of a dictionary.

# `CH2-L11`

Higher Order Functions Practice

Doc2Doc needs a way to restore documents from saved backups. However, not all original documents may have backups, and some backups might be corrupted.
Assignment

Complete the restore_documents function in one line - if you can. It takes two tuples of document strings, originals and backups, as input and returns a set.

    Convert all documents to the same case with .upper() for comparison.
    Filter out documents that are corrupted strings of random numbers with .isdigit().
    Return the combined originals and backups tuples, removing any duplicates using a set.

Tip

I used map, filter and lambda functions to complete the function on one line, but it's split up by multi-line formatting for your readability.

# `CH2-L10`

Zip

The zip function takes two iterables (in this case lists), and returns a new iterable where each element is a tuple containing one element from each of the original iterables.

``` py
a = [1, 2, 3]
b = [4, 5, 6]

c = list(zip(a, b))
print(c)
# [(1, 4), (2, 5), (3, 6)]
```

Assignment

Complete the pair_document_with_format function. It takes two lists of strings as input:

    doc_names: the names of documents
    doc_formats: the file formats of the documents

    zip up the lists into a single list of tuples with the names as the first index and the formats as the second index in each tuple.
    filter the list of tuples to only include tuples where the format is one of the given valid_formats.

Return the result as a list.

# `CH2-L8`

Map, Filter, and Reduce Review

Higher-order functions like map, filter, and reduce, allow us to avoid stateful iteration and mutations of variables.

Take a look at this imperative code that calculates the factorial of a number:

``` py
def factorial(n):
    # a procedure that continuously multiplies
    # the current result by the next number
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result
```

Here's the same factorial function using reduce:

``` py
import functools

def factorial(n):
    return functools.reduce(lambda x, y: x * y, range(1, n + 1))
```

In the functional example, we're just combining functions to get the result we want. There's no need to reassign variables or keep track of the program's state in a loop.

A loop is inherently stateful. Depending on which iteration you're on, the i variable has a different value.

# `CH2-L7`

Reduce

The built-in functools.reduce() function takes a function and a list of values, and applies the function to each value in the list, accumulating a single result as it goes.

reduce function

``` py
# import functools from the standard library
import functools

def add(sum_so_far, x):
    print(f"sum_so_far: {sum_so_far}, x: {x}")
    return sum_so_far + x

numbers = [1, 2, 3, 4]
sum = functools.reduce(add, numbers)
# sum_so_far: 1, x: 2
# sum_so_far: 3, x: 3
# sum_so_far: 6, x: 4
# 10 doesn't print, it's just the final result
print(sum)
# 10
```

Notice that we are passing the function add without the ().

It means that reduce will take care of the execution and pass the parameters for you.

Think of passing add like handing someone a recipe (the instructions), instead
of the finished dish (the result of the execution).
Assignment

Complete the join and the join_first_sentences functions.

    Complete the join function. It's a helper function we'll use in join_first_sentences.
        It takes two inputs:
            A doc_so_far accumulator string - similar to the sum_so_far variable in the example above.
            A sentence string - this is the next string we want to add to the accumulator.
        Returns the result of concatenating the "doc" and "sentence" strings together, with a period and a space in between. For example:

``` py
doc = "This is the first sentence"
sentence = "This is the second sentence"
print(join(doc, sentence))
# This is the first sentence. This is the second sentence
```

    Complete the join_first_sentences function.
        It accepts two arguments:
            A list of sentence strings
            An integer n
        If n is zero, just return an empty string.
        Use functools.reduce() with your join function to combine the sliced sentences into a single string, adding a final period without a trailing space.

Use list slicing to get the first n sentences.

Here's an example of the expected behavior:

``` py
joined = join_first_sentences(
    ["This is the first sentence", "This is the second sentence", "This is the third sentence"],
    2
)
print(joined)
# This is the first sentence. This is the second sentence.
```

# `CH2-L6`

Filter

The built-in filter function takes a function and an iterable (in this case a list) and returns an iterator that only contains elements from the original iterable where the result of the function on that item returned True.

filter function

In Python:

``` py
def is_even(x):
    return x % 2 == 0

numbers = [1, 2, 3, 4, 5, 6]
evens = list(filter(is_even, numbers))
print(evens)
# [2, 4, 6]
```

Assignment

Complete the remove_invalid_lines function. It accepts a document as input. It should:

    Use the built-in filter function and a lambda to return a copy of the input document
    Remove any lines that start with a - character.
    Keep all other lines and preserve trailing newlines.

For example, this:

* Star Wars episode 1 is underrated
- Star Wars episode 9 is fine
* Star Wars episode 3 is the best

Should become:

* Star Wars episode 1 is underrated
* Star Wars episode 3 is the best

Tips

The splitlines method does not preserve trailing newlines and may cause your output to fail the tests.

The following methods may be useful:

``` py
.join

"\n".join(["a", "b", "c"])
# a
# b
# c
```

``` py
.startswith

s = "hello"
s.startswith("h")
# True
s.startswith("o")
# False
```

``` py
.split

s = """hello
world"""
lines = s.split("\n")
# ['hello', 'world']
```


# `CH2-L5`

Map

"Map", "filter", and "reduce" are three commonly used higher-order functions in functional programming.

In Python, the built-in map function takes a function and an iterable (in this case a list) as inputs. It returns an iterator that applies the function to every item, yielding the results.

map function

With map, we can operate on lists without using loops and nasty stateful variables. For example:

``` py
def square(x):
    return x * x

nums = [1, 2, 3, 4, 5]
squared_nums = map(square, nums)
print(list(squared_nums))
# [1, 4, 9, 16, 25]
```

The list type constructor, list() converts the map object back into a standard list.
Assignment

Markdown supports two different styles of bullet points, - and *. We prefer *, so, we need a function to convert any - bullet points to * bullet points.

Complete the change_bullet_style function. It takes a document (a string) as input, and returns a single string as output. The returned string should have any lines that start with a - character replaced with a * character.

For example, this:

- This is a bullet
- This is a bullet

Becomes:

* This is a bullet
* This is a bullet

Use the built-in map function to apply the provided convert_line function to each line of the input string. Use .split() and .join() to split the document into a list of lines, and then join the lines back together. This should preserve the original line breaks. Don't use the .replace() string method.

Examples of split and join:

``` py
# my_document is a string with newlines
lines_list = my_document.split("\n")

rejoined_doc = "\n".join(lines_list)
```


# `CH2-L3`

First Class and Higher Order Functions

A programming language "supports first-class functions" when functions are treated like any other variable. That means functions can be passed as arguments to other functions, can be returned by other functions, and can be assigned to variables.

    First-class function: A function that is treated like any other value
    Higher-order function: A function that accepts another function as an argument or returns a function

Python supports first-class and higher-order functions.
First-Class Example

``` py
def square(x):
    return x * x
```

``` py
# Assign function to a variable
f = square

print(f(5))
# 25
```

Higher-Order Example

``` py
def square(x):
    return x * x

def my_map(func, arg_list):
    result = []
    for i in arg_list:
        result.append(func(i))
    return result

squares = my_map(square, [1, 2, 3, 4, 5])
print(squares)
# [1, 4, 9, 16, 25]
```

# `CH2-L2`

Anonymous Functions

Anonymous functions have no name, and in Python, they're called lambda functions after lambda calculus. Here's a lambda function that takes a single argument x and returns the result of x + 1:

``` py
lambda x: x + 1
```

Notice that the expression x + 1 is returned automatically, no need for a return statement. And because functions are just values, we can assign the function to a variable named add_one:

``` py
add_one = lambda x: x + 1
print(add_one(2))
# 3
```

Lambda functions might look scary, but they're still just functions. Because they simply return the result of an expression, they're often used for small, simple evaluations. Here's an example that uses a lambda to get a value from a dictionary:

``` py
get_age = lambda name: {
    "lane": 29,
    "hunter": 69,
    "allan": 17
}.get(name, "not found")
print(get_age("lane"))
# 29
```

Assignment

Complete the file_type_getter function. This function accepts a list of tuples, where each tuple contains:

    A "file type" (e.g. "code", "document", "image", etc)
    A list of associated file extensions (e.g. [".py", ".js"] or [".docx", ".doc"])

First, use loops to create a dictionary that maps each file extension to its corresponding file type, based on the input tuples. For example, the resulting dictionary might be:

``` py
{
    ".doc": "text",
    ".docx": "document",
    ".py": "code",
    ".jpg": "image"
}
```

Next, return a lambda function that accepts a string (a file extension) and returns the corresponding file type. If the extension is not found in the dictionary, the lambda function should return "Unknown". I used the .get dictionary method to handle this.

# `CH1-L12`

Doc2Doc should seamlessly convert hex triplet color codes to RGB values. Hex colors are an efficient means of representing color with only 6 characters. RGB values combine red, green and blue light to electronically display the entire color spectrum.
Assignment

Debug the hex_to_rgb function. hex_to_rgb should take a hex triplet color code and return three integers for the RGB values using int(). One of the arguments used in int() is incorrect, examine the documentation to see how to convert hexadecimal values.

Use the provided is_hexadecimal function inside of hex_to_rgb to check if its input is valid. If the input is not a six character long hexadecimal string, raise an exception "not a hex color string".

Example:

``` py
red_val, green_val, blue_val = hex_to_rgb("A020F0")

print(red_val)
# prints 160

print(green_val)
# prints 32

print(blue_val)
# prints 240
```

hex to rgb

# `CH1-L9`

Debugging FP

It's nearly impossible, even for tenured senior developers, to write perfect code the first time. That's why debugging is such an important skill. The trouble is, sometimes you have these "elegant" (sarcasm intended) one-liners that are tricky to debug:

``` py
def get_player_position(position, velocity, friction, gravity):
    return calc_gravity(calc_friction(calc_move(position, velocity), friction), gravity)
```

If the output of get_player_position is incorrect, it's hard to know what's going on inside that black box. Break it up! Then you can inspect the moved, slowed, and final variables more easily:

``` py
def get_player_position(position, velocity, friction, gravity):
    moved = calc_move(position, velocity)
    slowed = calc_friction(moved, friction)
    final = calc_gravity(slowed, gravity)
    print("Given:")
    print(f"position: {position}, velocity: {velocity}, friction: {friction}, gravity: {gravity}")
    print("Results:")
    print(f"moved: {moved}, slowed: {slowed}, final: {final}")
    return final
```

Once you've run it, found the issue, and solved it, you can remove the print statements.
Assignment

Fix the format_line function. It should apply the following transformations in order:

    Strip whitespace from the beginning and end of the line.
    Capitalize every character in the line.
    Remove any periods from the line.
    Suffix the line with an ellipsis: words go here...

Run the code. You should see that some subtle bugs are present.

Break up the function to make it easier to debug. Use print() statements to see what's going on at each step.
Tips

Be careful about whitespace! It's easy to miss in console output. I sometimes add a character, like a | to the beginning and end of a string to make whitespace more obvious when print debugging.

    .replace(old, new) can be used to replace all occurrences of a character in a string.
    .upper() capitalizes an entire string, .capitalize() capitalizes the first letter.
    .strip() removes whitespace from the beginning and end of a string, .lstrip() and .rstrip() remove whitespace from the left and right respectively.


# `CH1-L6`

It's Math

Functional programming tends to be popular amongst developers with a strong mathematical background. After all, a math equation isn't procedural: it's declarative. Take the following math equation:

`avg = Σx/N`

To put this calculation in plain English:

    Σ is just the Greek letter Sigma, and it represents "the sum of a collection".
    x is the collection of numbers we're averaging.
    N is the number of elements in the collection.
    avg is equal to the sum of all the numbers in collection "x" divided by the number of elements in collection "x".

So, the equation really just says that avg is the average of all the numbers in collection "x". This math equation is a declarative way of writing "calculate the average of a list of numbers". Here's some imperative Python code that does the same thing:

``` python
def get_average(nums):
    total = 0
    for num in nums:
        total += num
    return total / len(nums)
```

However, with functional programming, we would write code that's a bit more declarative:

``` python
def get_average(nums):
    return sum(nums) / len(nums)
```

Here we're not keeping track of state (the total variable in the first example is "stateful"). We're simply composing functions together to get the result we want.
Assignment

In the world of document conversion, we sometimes need to handle fonts and font sizes.

Complete the get_median_font_size function. Given a list of numbers representing font sizes, return the median of the list.

For example:

``` python
[1, 2, 3] => 2
[10, 8, 7, 5] => 7
```

Notice the second list is out of order. Sort the list so that it is in ascending order, then find the middle index, and return the middle number. If there is an even amount of numbers, return the smaller of the two middle numbers (I know it's not a true median, but good for our purposes). If the list is empty, just return None.

Here are some helpful docs:

    sorted
    len
    // (floor division)

To be a good little functional programmer, your code for this lesson should not:

    Use loops
    Mutate any variables (it's okay to create new ones)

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

