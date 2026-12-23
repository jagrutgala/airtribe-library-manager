# Library Manager

Run the `main.py` file.

```bash
python main.py
```

# Questions

## Why is LibraryItem abstract, and what happens if DVD forgets to write late_fee()?

LibraryItem is an abstract class, serving as a contract to implement various items available in the library. The abstract class ensures that all child classes are compliant with the library management system.
If the DVD class forgets to implement the `late_fee` method, then when we try to create an object of the DVD class, it will give a runtime TypeError stating we need to implement the missing `late_fee` method.


## What happens when you read item.__available from outside the class, and why do we use is_available() instead?

An `_ _` class field in Python makes it private such that when an object is created from it, that property is not available under the same name. If we try to access it outside of the class, it is going to say that the field is not available and raise an `AttributeError`.
Now if we want to gain access to the value in the private field, we need to use the `is_available()` method.


## What is the difference between LibraryItem.total_items and self.title?

`LibraryItem.total_items` is a class-level field, which is a shared field between all instances of the class. The `LibraryItem.total_items` always points to the same memory address for all the instances.
`self.title` is an instance-level field, which is not shared and has unique memory address for each instance.
