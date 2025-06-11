## `CH6-L12`

Polymorphism Practice

Let's continue working on the card game we started in an earlier practice problem.
Assignment

Complete the Card class:

    Define a constructor that takes rank and suit as parameters and sets rank, suit, rank_index, and suit_index instance variables.
        You will need the indexes of the ranks, and suits to help you compare them against each other. Keep in mind that a rank and a suit are just strings within a list.
    Overload the following comparison operators:
        ==: __eq__
        >: __gt__
        <: __lt__

Ranking the Cards

A card is "greater than" another card if it has a higher rank. However, if the ranks are the same, the card with the higher suit is "greater than" the other card. This same logic applies to the "less than" operator. The "equal to" operator should check that the rank AND suit are equal.

The suits and ranks are defined as global variables. The lower the index, the lower the rank or suit.
Tips

The .index list method is very useful when trying to determine the index of an element in a list.

## `CH6-L10`

Operator Overload Review

As we discussed in the last assignment, operator overloading is the practice of defining custom behavior for standard Python operators. Here's a list of how the operators translate into method names.
Operation Operator Method
Addition + `__add__`
Subtraction - `__sub__`
Multiplication * `__mul__`
Power ** `__pow__`
Division / `__truediv__`
Floor Division // `__floordiv__`
Remainder (modulo) % `__mod__`
Bitwise Left Shift << `__lshift__`
Bitwise Right Shift >> `__rshift__`
Bitwise AND & `__and__`
Bitwise OR | `__or__`
Bitwise XOR ^ `__xor__`
Bitwise NOT ~ `__invert__`

## `CH6-L4`

Dragon Area

Our Unit class has its simple version of in_area - it just checks if the center point of the unit is within the given area. But the Dragon is a big creature, and it doesn't make sense to check if a single point is within the area. So, we'll use a hit box instead!

This is the current behavior:

point in area

We want to change it so that a dragon is within an area if its hit box overlaps with it:

hit box in area

Since Dragon is a child class of Unit, it can override the in_area of the Unit class with its own behavior. Yay polymorphism! The Dragon still acts like a Unit (has an in_area method), but it has its own implementation.
Assignment

    Complete the Dragon's constructor:
        Call constructor of the Unit class with the provided parameters
        Set the dragon-specific parameters as instance variables
        Create a new private __hit_box member. It's a Rectangle object representing the dragon's hit box. See the tips below if you need help.
    Override the in_area method in the Dragon class:
        Create a new rectangle object with the given corner positions.
        Use the rectangle's overlaps method to check if the Dragon's self.__hit_box is inside it, and return the result.

The given pos_x and pos_y for any unit is the center point of that unit!
Tips

    The super() function allows you to call methods of a parent class.
    To calculate the Dragon's hit box:
        x1 should be the dragon's pos_x (center x) minus half of its width.
        y1 should be the dragon's pos_y (center y) minus half of its height.
        x2 should be the dragon's pos_x (center x) plus half of its width.
        y2 should be the dragon's pos_y (center y) plus half of its height.

## `CH6-L3`

To determine if two rectangles overlap, you can check if they are separate in either the x or y dimension. If they aren't separate in either dimension, they must overlap.

A common way to represent a rectangle is by the coordinates of its bottom-left and top-right corners. Let's say we have two rectangles, `rect1` and `rect2`, defined as follows:

* `rect1`: `(x1, y1, x2, y2)` where `(x1, y1)` is the bottom-left corner and `(x2, y2)` is the top-right corner.
* `rect2`: `(x3, y3, x4, y4)` where `(x3, y3)` is the bottom-left corner and `(x4, y4)` is the top-right corner.

The two rectangles do **not** overlap if one of the following four conditions is true:

1.  `rect1` is entirely to the right of `rect2`. (`x1 >= x4`)
2.  `rect2` is entirely to the right of `rect1`. (`x3 >= x2`)
3.  `rect1` is entirely above `rect2`. (`y1 >= y4`)
4.  `rect2` is entirely above `rect1`. (`y3 >= y2`)

If none of these conditions are met, the rectangles overlap.

Here is a Python function that implements this logic:

```python
def do_rectangles_overlap(rect1, rect2):
  """
  Checks if two rectangles overlap.

  Args:
    rect1: A tuple representing the first rectangle (x1, y1, x2, y2).
    rect2: A tuple representing the second rectangle (x3, y3, x4, y4).

  Returns:
    True if the rectangles overlap, False otherwise.
  """
  # Unpack rectangle coordinates for clarity
  x1, y1, x2, y2 = rect1
  x3, y3, x4, y4 = rect2

  # Check for non-overlapping conditions
  if x1 >= x4 or x3 >= x2:
    return False
  if y1 >= y4 or y3 >= y2:
    return False

  return True

# Example Usage:
# Overlapping rectangles
rectangle1 = (0, 0, 5, 5)
rectangle2 = (3, 3, 8, 8)
print(f"Rectangles {rectangle1} and {rectangle2} overlap: {do_rectangles_overlap(rectangle1, rectangle2)}")

# Non-overlapping rectangles
rectangle3 = (0, 0, 2, 2)
rectangle4 = (3, 3, 5, 5)
print(f"Rectangles {rectangle3} and {rectangle4} overlap: {do_rectangles_overlap(rectangle3, rectangle4)}")

# Rectangles that touch at the edges (not considered overlapping by this logic)
rectangle5 = (0, 0, 2, 2)
rectangle6 = (2, 0, 4, 2)
print(f"Rectangles {rectangle5} and {rectangle6} overlap: {do_rectangles_overlap(rectangle5, rectangle6)}")
```

This code defines a function `do_rectangles_overlap` that takes two tuples, each representing a rectangle. It first unpacks the coordinates for better readability. Then, it checks the four conditions for non-overlap. If any of these conditions are true, it immediately returns `False`. If all checks fail, it means the rectangles must overlap, and the function returns `True`. The examples demonstrate how to use the function with both overlapping and non-overlapping rectangles.

## `CH5-L15`

Inheritance Practice

Siege weapons (battering rams, catapults, etc.) are special units in Age of Dragons. Let's write the logic for how they move around the map.
Challenge

Complete the Siege, BatteringRam, and Catapult classes:

    Complete the Siege class:
        Complete the constructor. It accepts two parameters (in order) and sets them as public instance variables with the same name: max_speed and efficiency
        Complete the get_trip_cost() method. It calculates the cost of a trip and returns it. The formula for calculating the cost is: (distance / efficiency) * food_price. It costs food to move siege weapons, those things are heavy!
        Leave the get_cargo_volume() method as empty. Use the pass keyword. Child classes will override this method.
    Complete the BatteringRam class:
        Complete the constructor. It calls the parent constructor, then sets the extra battering-ram-only instance variables as member variables.
        The get_trip_cost() method uses the parent method to calculate the cost of food for a trip, plus the extra cost of carrying a load. The formula for calculating the cost: get_trip_cost() + (load_weight * 0.01)
        The get_cargo_volume() method calculates and returns the cargo capacity in cubic meters. To get the volume of the battering-ram's 'cargo' (bed_area), multiply its area by its depth, which is always 2 meters.
    Complete the Catapult class:
        The constructor calls the parent constructor, then sets the extra catapult-only instance variable as a member variable.
        Do not override the get_trip_cost() method. It's inherited from the parent class.
        The get_cargo_volume() method just returns the cargo capacity of the catapult. This is already set by the constructor.

## `CH5-L13`

Dragons Fight

We've created a lot of classes in this course, now let's write some code that uses them. Let's have ourselves a little dragon fight.
Assignment

Complete the bottom half of the main() function using two for-loops:

    Iterate over all the dragons and describe() each one in order.
    Iterate over all the dragons again and have each dragon breathe_fire at coordinate x=3, y=3. Pass in all the other dragons (not the one currently breathing fire) as the units parameter, so we can see if they get hit.

Pass in the dragons in the same order as the original list, excluding the current dragon. For example, when Blue Dragon breathes fire, it should check to breathe fire on the other dragons in this order:

    Green Dragon
    Red Dragon
    Black Dragon

Example Output

When you describe the dragons, your output should look like this:

Green Dragon is at 0/0
Red Dragon is at 2/2
Blue Dragon is at 4/3
Black Dragon is at 5/-1

The output of the first dragon breathing fire should look like this:

====================================
Green Dragon breathes fire at 3/3 with range 1
------------------------------------
Red Dragon is hit by the fire
Blue Dragon is hit by the fire
====================================
Red Dragon breathes fire at 3/3 with range 2
------------------------------------

Tips
Copying a List

To get a new copy of a list, use the copy() method. If you just do new_list = old_list, your new variable will just be a reference to the original list... which is not what we want.

nums = [4, 3, 2, 1]
nums_copy = nums.copy()
# nums_copy is [4, 3, 2, 1]

Delete from a List

fruits = ["apple", "banana", "cherry", "kiwi"]
del fruits[1]
fruits is ["apple", "cherry", "kiwi"]

## `CH5-L12`

Dragons

In "Age of Dragons" there are Orcs, Humans, Goblins, Dragons, etc. All of those different creatures are called "units". The only thing specific to a unit is that it has a position on the game map (x and y coordinates) and a name.

Dragons are a specific type of unit. They can breathe fire in a large area dealing damage to any units touched by its fiery blaze.
The Game Grid

Our game map is just a Cartesian plane.

cartesian
Example of Fire Breath

breath hitting unit

The example above uses a __fire_range of 1 centered at (1, 1).
Assignment

Complete the following methods:

    Complete the unit's in_area method. It accepts an "area" represented by four points: x_1, y_1, x_2, and y_2. The coordinates x_1 and y_1 represent the bottom-left corner, while x_2 and y_2 represent the top-right corner.
        Determine if the unit is within the given area by using the unit's position coordinates pos_x and pos_y.
        Return True if the unit's position falls inside or on the edge of the rectangle. Otherwise, return False.
    Complete the dragon's breathe_fire method. It causes the dragon to breathe a swath of fire at the target area.
        The target area is centered at (x, y). The area stretches for __fire_range in both directions inclusively.
        Iterate over each unit in the units list, and check if the unit is in the area. If it is, add it to a new list that keeps track of the units hit by the blast.
        Return the list of units hit by the blast.


## `CH5-L5`

Inheritance Hierarchy

There is no (technical) limit to how deeply we can nest an inheritance tree. For example:

Tiger inherits from Feline inherits from Animal inherits from LivingThing.

That said, be careful! New programmers often get carried away. You should never think to yourself:

    "Well most wizards are elves... so I'll just have Wizard inherit from Elf"

A good child class is a strict subset of its parent class.
Assignment

Let's add a new game unit: Crossbowman. A crossbowman is always an archer, but not all archers are crossbowmen. Crossbowmen have several arrows, but they have an additional method: triple_shot().

    Complete the use_arrows method on the Archer class. It should remove num arrows, but if there aren't enough arrows to remove, it should raise a not enough arrows exception instead.
    Complete the Crossbowman class.
        Its constructor should call its parent's constructor.
        Its triple_shot method should:
            Use 3 arrows
            Return the string TARGET was shot by 3 crossbow bolts where TARGET is the name of the Human that was shot (any Human can be a target).


## `CH5-L1`

Inheritance

We've made it to the holy grail of object-oriented programming: inheritance.

Non-OOP languages like Go and Rust support encapsulation and abstraction... almost every language does. Inheritance, on the other hand, is typically unique to class-based languages like Python, Java, and Ruby.
What Is Inheritance?

Inheritance allows a "child" class, to inherit properties and methods from "parent" class. It's a way to share code between classes. For example, say we have this Aircraft class:

class Aircraft:
    def __init__(self, height, speed):
        self.height = height
        self.speed = speed

    def fly_up(self):
        self.height += self.speed

And say we want to also model more specific kinds of aircraft. We could create a more specific Helicopter class like this:

class Helicopter:
    def __init__(self, height, speed):
        self.height = height
        self.speed = speed
        self.direction = 0

    def fly_up(self):
        self.height += self.speed

    def rotate(self):
        self.direction += 90

Trouble is, we've rewritten a lot of the same code twice... wouldn't it be nice if a Helicopter could just take all the behavior from an Aircraft, and then just add its own unique behavior on top of that? Well, it can! We'll just make Helicopter a child class of Aircraft:

class Helicopter(Aircraft):
    def __init__(self, height, speed):
        super().__init__(height, speed)
        self.direction = 0

    def rotate(self):
        self.direction += 90

By adding Aircraft in parentheses after Helicopter, we're saying "make Helicopter a child class of Aircraft". Now Helicopter inherits all the properties and methods of Aircraft!

The super() method returns a proxy of the parent class, meaning we can use it to call the parent class's constructor. So the Helicopter's constructor says "first, call the Aircraft constructor, and then additionally set the direction property".

Now, say we want to create a Jet class. Again, because all jets are aircraft, we can inherit from Aircraft again. One parent class can have as many child classes as you want.

class Jet(Aircraft):
    def __init__(self, speed):
        # Jets always start on the ground
        super().__init__(0, speed)

    def go_supersonic(self):
        self.speed *= 2

Assignment

In Age of Dragons, all the archers are humans, but not all humans are necessarily archers. All humans have a name, but only archers have a __num_arrows property.

Complete the Archer class. It should inherit the Human class.

    Its constructor should:
        Call the parent constructor
        Set the private __num_arrows property based on the constructor parameter
    Its get_num_arrows() method should return the number of arrows the archer has.



## `CH4-L7`

Abstraction Practice

Let's work on a prototype card game that will eventually be added to Age of Dragons.
Assignment

Finish the DeckOfCards class. The SUITS and RANKS of each card have been provided for you as class variables. You won't need to modify them, but you will need to use them.

    Complete the constructor:
        Initialize a private empty list called cards.
        Fill that empty list by calling the create_deck method within the constructor.
    Complete the create_deck(self) method:
        Create a (Rank, Suit) tuple for all 52 cards in the deck and append them to the cards list.

Order matters! The cards should be appended to the list in the following order: all ranks of hearts, then diamonds, then clubs, and finally spades. Within each suit, the cards should be ordered from lowest rank (Ace) to highest rank (King).

    Complete the shuffle_deck(self) method:
        Use the random.shuffle() method (available from the random package) to shuffle the cards in the deck.
    Complete the deal_card(self) method:
        .pop() the first card off the top of the deck (top of the deck is the end of the list) and return it. If there are no cards left in the deck the method should instead return None.


