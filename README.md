Overview

This assignment demonstrates polymorphism in Python using classes that represent different vehicles (or animals). Each class defines a move() method, but the behavior changes depending on the type of object — showcasing one of the key principles of Object-Oriented Programming (OOP).

🎯 Learning Objectives

Understand polymorphism in Python.

Implement classes with the same method name but different behaviors.

Use a loop to call methods on multiple objects in a uniform way.

📂 Files in this Project

OOP.py → Main Python script containing class definitions and the demonstration of polymorphism.

📝 How It Works

Define multiple classes (Car, Plane, Boat, Bicycle).

Each class implements its own version of the move() method.

Store all class objects in a list.

Use a loop to call .move() on each object, showing different results.

💻 Example Output
🚗 Driving on the road!
✈️ Flying in the sky!
⛵ Sailing on the water!
🚴 Riding on the track!

📚 Key Takeaways

Polymorphism allows you to use the same method name across multiple classes.

The behavior depends on the object that is calling the method.

This makes your code clean, reusable, and scalable.

🛠️ How to Run

Clone the repo or download the file.

Open a terminal in the project folder.

Run the script:

python week5_polymorphism.py
