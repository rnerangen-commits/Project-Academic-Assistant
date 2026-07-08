import math

# Subjects dictionary as specified by the user
SUBJECTS = {
    "tech_comm":          {"name": "Technical Communication II", "total": 32, "credits": 2},
    "eng_graphics":        {"name": "Engineering Graphics", "total": 94, "credits": 4},
    "dsa":                 {"name": "Data Structures and Algorithm", "total": 114, "credits": 4},
    "eng_practices":       {"name": "Engineering practices Lab (Civil and Mechanical)", "total": 26, "credits": 2},
    "probability":         {"name": "Probability and Inferential Statistics", "total": 58, "credits": 4},
    "tamil_tech":          {"name": "Tamil and Technology", "total": 15, "credits": 1},
    "digital_principles":  {"name": "Digital Principles and Computer Architecture", "total": 73, "credits": 3},
    "python_prog":         {"name": "Python Programming", "total": 54, "credits": 3},
}

# Syllabus Modules for each subject
MODULES = {
    "tech_comm": [
        {"title": "Unit 1: Introduction to Technical Communication", "topics": ["Listening and Speaking Skills", "Phonetics and Pronunciation", "Conversational English", "Active Listening Techniques"]},
        {"title": "Unit 2: Reading and Vocabulary Development", "topics": ["Reading Comprehension", "Speed Reading Techniques", "Technical Vocabulary", "Word Formation and Context Clues"]},
        {"title": "Unit 3: Elements of Grammar and Technical Writing", "topics": ["Parts of Speech & Tenses", "Sentence Structures", "Cohesive Devices", "Paragraph Writing & Summarizing"]},
        {"title": "Unit 4: Report Writing and Proposals", "topics": ["Types of Technical Reports", "Structure of a Report", "Writing Business Proposals", "Documentation and Formatting"]},
        {"title": "Unit 5: Presentation Skills and Group Discussions", "topics": ["Body Language & Delivery", "Visual Aids & Slide Design", "Group Discussion Strategies", "Mock Interview Preparation"]}
    ],
    "eng_graphics": [
        {"title": "Unit 1: Plane Curves and Freehand Sketching", "topics": ["Conics (Ellipse, Parabola, Hyperbola)", "Involutes and Cycloids", "Orthographic Projection Principles", "Freehand Sketching of 3D Objects"]},
        {"title": "Unit 2: Projection of Points, Lines, and Planes", "topics": ["Projection of Points in Four Quadrants", "Projection of Straight Lines (True Length/Inclination)", "Projection of Plane Surfaces (Triangular, Pentagonal, Circular)"]},
        {"title": "Unit 3: Projection of Solids", "topics": ["Projection of Prisms and Pyramids", "Projection of Cylinders and Cones", "Axis Inclined to One Reference Plane"]},
        {"title": "Unit 4: Section of Solids and Development of Surfaces", "topics": ["Section Planes and Sectional Views", "True Shape of Sections", "Development of Lateral Surfaces (Prisms, Pyramids, Cylinders, Cones)"]},
        {"title": "Unit 5: Isometric and Perspective Projections", "topics": ["Isometric Scale and Isometric Projection", "Isometric Views of Simple and Compound Solids", "Perspective Projection of Prisms and Pyramids"]}
    ],
    "dsa": [
        {"title": "Unit 1: Introduction and Linear Data Structures", "topics": ["Abstract Data Types (ADTs)", "List ADT (Array, Singly Linked List, Doubly Linked List)", "Stack ADT (Implementation, Applications like Parenthesis Matching)", "Queue ADT (Circular Queue, Deque)"]},
        {"title": "Unit 2: Non-Linear Data Structures - Trees", "topics": ["Tree Terminology and Traversals (Inorder, Preorder, Postorder)", "Binary Search Tree (BST) Operations", "AVL Trees (Rotations and Balancing)", "Binary Heaps and Heap Sort"]},
        {"title": "Unit 3: Non-Linear Data Structures - Graphs", "topics": ["Graph Representations (Adjacency Matrix/List)", "Graph Traversals (BFS, DFS)", "Topological Sort", "Shortest Path Algorithms (Dijkstra, Floyd-Warshall)", "Minimum Spanning Trees (Prim, Kruskal)"]},
        {"title": "Unit 4: Sorting, Searching, and Hashing", "topics": ["Sorting Algorithms (Insertion, Shell, Quick, Merge)", "Linear and Binary Search", "Hashing Techniques & Hash Functions", "Collision Resolution (Chaining, Open Addressing)"]},
        {"title": "Unit 5: Algorithm Design Techniques", "topics": ["Divide and Conquer (Merge Sort, Binary Search)", "Greedy Algorithms (Huffman Coding, Fractional Knapsack)", "Dynamic Programming (Floyd-Warshall, 0/1 Knapsack)", "Backtracking (N-Queens)"]}
    ],
    "eng_practices": [
        {"title": "Unit 1: Civil Engineering Practices", "topics": ["Plumbing: Pipeline joints, valves, water meter fitting", "Woodwork: Half-lap joint, Mortise & Tenon joint"]},
        {"title": "Unit 2: Mechanical Engineering Practices", "topics": ["Welding: Butt joints, Lap joints, T-joints", "Machining: Turning, Facing, Drilling", "Sheet Metal Work: Trays, Funnels"]},
        {"title": "Unit 3: Electrical Engineering Practices", "topics": ["Residential house wiring (staircase, fluorescent lamp)", "Measurement of electrical quantities (voltage, current, power)", "Earthing principles and safety practices"]},
        {"title": "Unit 4: Electronics Engineering Practices", "topics": ["Soldering simple electronic circuits on PCB", "Study of logic gates, resistors, capacitors, and diodes", "Assembling a battery charger/power supply circuit"]},
        {"title": "Unit 5: Laboratory Safety and Project Execution", "topics": ["General safety guidelines in workshop", "Tool handling and maintenance", "Mini project documentation and showcase"]}
    ],
    "probability": [
        {"title": "Unit 1: Probability and Random Variables", "topics": ["Axioms of Probability & Conditional Probability", "Bayes' Theorem", "Discrete and Continuous Random Variables", "Mathematical Expectation, Variance, and Moments"]},
        {"title": "Unit 2: Standard Distributions", "topics": ["Discrete: Binomial, Poisson, Geometric Distributions", "Continuous: Uniform, Exponential, Normal Distributions", "Applications and Properties of Distributions"]},
        {"title": "Unit 3: Two-Dimensional Random Variables", "topics": ["Joint Distributions (Discrete & Continuous)", "Marginal and Conditional Distributions", "Covariance and Correlation Coefficient", "Linear Regression and Central Limit Theorem"]},
        {"title": "Unit 4: Testing of Hypothesis", "topics": ["Large Sample Tests (Z-test for mean and proportion)", "Small Sample Tests (t-test for mean, F-test for variance)", "Chi-Square Test for Goodness of Fit and Independence of Attributes"]},
        {"title": "Unit 5: Design of Experiments", "topics": ["Analysis of Variance (ANOVA)", "One-Way Classification (Completely Randomized Design)", "Two-Way Classification (Randomized Block Design)", "Latin Square Design"]}
    ],
    "tamil_tech": [
        {"title": "Unit 1: Weaving and Ceramic Technology in Ancient Tamil Literature", "topics": ["Weaving technology in Sangam era", "Ceramics and pottery findings in Keezhadi excavations", "Textile design and dyeing processes in ancient Tamil Nadu"]},
        {"title": "Unit 2: Agriculture, Irrigation, and Metallurgy", "topics": ["Kallanai Dam (Grand Anicut) - Ancient civil engineering", "Iron and steel making (Wootz steel production)", "Agriculture tools and water management techniques"]},
        {"title": "Unit 3: Scientific Thoughts in Tamil Literature", "topics": ["Concepts of nature, astronomy, and geography in Sangam poetry", "Traditional medicine (Siddha) and health science"]},
        {"title": "Unit 4: Marine Technology and Architecture of Tamils", "topics": ["Ship building and maritime trade of Cholas/Pandyas", "Ancient ports (Poompuhar, Muziris)", "Temple architecture and stone masonry (Mahabalipuram, Tanjore)"]},
        {"title": "Unit 5: Modern Technology in Tamil", "topics": ["Tamil Computing history and development", "Digitalization of ancient manuscripts", "Localization, Tamil keyboards, and Unicode standards"]}
    ],
    "digital_principles": [
        {"title": "Unit 1: Combinational Logic Circuits", "topics": ["Number Systems and Boolean Algebra", "Simplification using K-Maps", "Adders, Subtractors, Code Converters", "Multiplexers, Demultiplexers, Decoders, Encoders"]},
        {"title": "Unit 2: Synchronous Sequential Logic", "topics": ["Latches and Flip-Flops (SR, JK, D, T)", "Analysis of Clocked Sequential Circuits", "Design of Counters (Up/Down, Ring, Johnson)", "Shift Registers (SISO, SIPO, PISO, PIPO)"]},
        {"title": "Unit 3: Computer Organization and Instructions", "topics": ["Components of a Computer System", "Instruction Set Architecture (ISA)", "Addressing Modes", "MIPS Instruction Representation & Operations"]},
        {"title": "Unit 4: Processor and Pipeline Control", "topics": ["Datapath Design & Control Unit Implementation", "Pipelining Concepts and Hazards (Data, Control, Structural)", "Super-scalar Processors"]},
        {"title": "Unit 5: Memory System and I/O Organization", "topics": ["Memory Hierarchy: Cache Memory (Direct, Associative Mapping)", "Virtual Memory and Paging", "I/O Techniques: Interrupts, Direct Memory Access (DMA)", "Bus Structures"]}
    ],
    "python_prog": [
        {"title": "Unit 1: Algorithmic Problem Solving and Python Basics", "topics": ["Algorithms, Flowcharts, Pseudocode", "Python Interpreter, Interactive Mode, Script Mode", "Variables, Data Types, Operators, Expressions"]},
        {"title": "Unit 2: Control Flow and Functions", "topics": ["Conditional Statements (if, if-else, if-elif-else)", "Looping (while, for, break, continue, pass)", "Function Definition, Parameters, Arguments, Return Values", "Recursion and Lambda Functions"]},
        {"title": "Unit 3: Compound Data Types", "topics": ["Lists (Operations, Slicing, Methods, List Comprehension)", "Tuples (Immutability, Packing/Unpacking)", "Dictionaries (Key-Value pairs, Methods)", "Sets (Operations, Methods)"]},
        {"title": "Unit 4: Files, Modules, and Packages", "topics": ["File Handling: Reading, Writing, Appending", "Command Line Arguments", "Importing Modules & Standard Libraries (math, random, os)", "Creating Custom Packages"]},
        {"title": "Unit 5: Exception Handling and OOP Concepts", "topics": ["Errors and Exception Handling (try-except-finally)", "Classes and Objects", "Attributes, Methods, Constructors (`__init__`)", "Inheritance and Polymorphism"]}
    ]
}

# --- Original Attendance Calculation ---
def RemainingPeriod(a, b):
    """
    Core RemainingPeriod logic as written in C:/Users/LENOVO/Desktop/Functions.py
    a: number of classes missed so far
    b: total classes in the semester
    """
    c = int(0.75 * b)
    d = b - a
    e = d - c
    return e

def RemainingClasses(attended, total):
    """
    Wrapper for compatibility.
    """
    required = math.ceil(0.75 * total)
    return attended - required

# --- Original GPA and Grade Point Calculations ---
def GPALoT(a, b, c, d, e):
    """
    Calculates Grade Point Average for Lab-Oriented Theory courses.
    a: theory assessment 1
    b: theory assessment 2
    c: lab assessment
    d: end semester theory exam
    e: end semester lab exam
    """
    f = ((a + b) / 150) * 19
    g = (c / 50) * 6
    h = (d / 100) * 25
    e /= 2
    return (f + g + h + e) / 100

def GPAL(a, b, c):
    """
    Calculates Grade Point Average for Lab courses.
    a: lab assessment 1
    b: lab assessment 2
    c: end semester lab exam
    """
    d = ((a + b) / 100) * 60
    c = (c / 50) * 40
    return (d + c) / 100

def GPAT(a, b, c):
    """
    Calculates Grade Point Average for Theory courses.
    a: internal assessment 1
    b: internal assessment 2
    c: end semester exam
    """
    a = (a / 75) * 24
    b = (b / 50) * 16
    c = (c / 100) * 60
    return (a + b + c) / 100

def calculate_gpa(subject_grades):
    """
    Computes GPA based on grades and credits.
    subject_grades: list of dicts like {'subject_key': 'tech_comm', 'grade': 'A+'}
    Returns:
        float: Calculated GPA out of 10.0
    """
    grade_points = {
        'O': 10, 'A+': 9, 'A': 8, 'B+': 7, 'B': 6, 'C': 5, 'U': 0, 'RA': 0
    }
    
    total_points = 0
    total_credits = 0
    
    for item in subject_grades:
        sub_key = item.get('subject_key')
        grade = item.get('grade', 'U').upper()
        
        # Get credits from SUBJECTS dictionary
        if sub_key in SUBJECTS:
            credits = SUBJECTS[sub_key]['credits']
            points = grade_points.get(grade, 0)
            total_points += points * credits
            total_credits += credits
            
    if total_credits == 0:
        return 0.0
        
    return round(total_points / total_credits, 2)
