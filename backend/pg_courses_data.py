"""
PG (Postgraduate) Course Data for Smart Classroom Scheduler
This file contains comprehensive course data for PG programs (M.Tech)
"""

# PG Course Data organized by semester
PG_COURSE_DATA = {
    1: [  # PG Semester 1
        {
            "code": "CS501",
            "name": "Advanced Data Structures and Algorithms",
            "type": "Core",
            "category": "Theory",
            "audit": False,
            "credits": 4
        },
        {
            "code": "CS502", 
            "name": "Advanced Computer Networks",
            "type": "Core",
            "category": "Theory",
            "audit": False,
            "credits": 4
        },
        {
            "code": "CS503",
            "name": "Advanced Database Systems",
            "type": "Core", 
            "category": "Theory",
            "audit": False,
            "credits": 4
        },
        {
            "code": "CS504",
            "name": "Research Methodology",
            "type": "Core",
            "category": "Theory", 
            "audit": False,
            "credits": 3
        },
        {
            "code": "CS505",
            "name": "Advanced Algorithms Lab",
            "type": "Core",
            "category": "Lab",
            "audit": False,
            "credits": 2
        },
        {
            "code": "CS506",
            "name": "Network Security Lab",
            "type": "Core",
            "category": "Lab",
            "audit": False,
            "credits": 2
        }
    ],
    2: [  # PG Semester 2
        {
            "code": "CS507",
            "name": "Machine Learning and Deep Learning",
            "type": "Core",
            "category": "Theory",
            "audit": False,
            "credits": 4
        },
        {
            "code": "CS508",
            "name": "Cloud Computing and Distributed Systems",
            "type": "Core",
            "category": "Theory",
            "audit": False,
            "credits": 4
        },
        {
            "code": "CS509",
            "name": "Cybersecurity and Cryptography",
            "type": "Core",
            "category": "Theory",
            "audit": False,
            "credits": 4
        },
        {
            "code": "CS510",
            "name": "Software Engineering and Project Management",
            "type": "Core",
            "category": "Theory",
            "audit": False,
            "credits": 3
        },
        {
            "code": "CS511",
            "name": "Machine Learning Lab",
            "type": "Core",
            "category": "Lab",
            "audit": False,
            "credits": 2
        },
        {
            "code": "CS512",
            "name": "Cloud Computing Lab",
            "type": "Core",
            "category": "Lab",
            "audit": False,
            "credits": 2
        }
    ],
    3: [  # PG Semester 3
        {
            "code": "CS513",
            "name": "Advanced Artificial Intelligence",
            "type": "Elective",
            "category": "Theory",
            "audit": False,
            "credits": 4
        },
        {
            "code": "CS514",
            "name": "Blockchain Technology and Applications",
            "type": "Elective",
            "category": "Theory",
            "audit": False,
            "credits": 4
        },
        {
            "code": "CS515",
            "name": "Internet of Things (IoT) and Edge Computing",
            "type": "Elective",
            "category": "Theory",
            "audit": False,
            "credits": 4
        },
        {
            "code": "CS516",
            "name": "Natural Language Processing",
            "type": "Elective",
            "category": "Theory",
            "audit": False,
            "credits": 4
        },
        {
            "code": "CS517",
            "name": "Computer Vision and Image Processing",
            "type": "Elective",
            "category": "Theory",
            "audit": False,
            "credits": 4
        },
        {
            "code": "CS518",
            "name": "Advanced AI Lab",
            "type": "Elective",
            "category": "Lab",
            "audit": False,
            "credits": 2
        },
        {
            "code": "CS519",
            "name": "IoT and Blockchain Lab",
            "type": "Elective",
            "category": "Lab",
            "audit": False,
            "credits": 2
        },
        {
            "code": "CS520",
            "name": "Research Project - Phase 1",
            "type": "Project",
            "category": "Project",
            "audit": False,
            "credits": 6
        }
    ],
    4: [  # PG Semester 4
        {
            "code": "CS521",
            "name": "Advanced Topics in Computer Science",
            "type": "Elective",
            "category": "Theory",
            "audit": False,
            "credits": 4
        },
        {
            "code": "CS522",
            "name": "Big Data Analytics and Data Mining",
            "type": "Elective",
            "category": "Theory",
            "audit": False,
            "credits": 4
        },
        {
            "code": "CS523",
            "name": "Advanced Software Testing and Quality Assurance",
            "type": "Elective",
            "category": "Theory",
            "audit": False,
            "credits": 4
        },
        {
            "code": "CS524",
            "name": "Professional Ethics and Research Ethics",
            "type": "Core",
            "category": "Theory",
            "audit": False,
            "credits": 2
        },
        {
            "code": "CS525",
            "name": "Advanced Topics Lab",
            "type": "Elective",
            "category": "Lab",
            "audit": False,
            "credits": 2
        },
        {
            "code": "CS526",
            "name": "Thesis/Dissertation",
            "type": "Project",
            "category": "Project",
            "audit": False,
            "credits": 12
        }
    ]
}

# PG Faculty data
PG_FACULTY_DATA = [
    {"name": "Dr. Sarah Johnson", "email": "sarah.johnson@university.edu", "department": "Computer Science"},
    {"name": "Prof. Michael Chen", "email": "michael.chen@university.edu", "department": "Computer Science"},
    {"name": "Dr. Emily Rodriguez", "email": "emily.rodriguez@university.edu", "department": "Computer Science"},
    {"name": "Prof. David Kumar", "email": "david.kumar@university.edu", "department": "Computer Science"},
    {"name": "Dr. Lisa Wang", "email": "lisa.wang@university.edu", "department": "Computer Science"},
    {"name": "Prof. James Anderson", "email": "james.anderson@university.edu", "department": "Computer Science"},
    {"name": "Dr. Maria Garcia", "email": "maria.garcia@university.edu", "department": "Computer Science"},
    {"name": "Prof. Robert Taylor", "email": "robert.taylor@university.edu", "department": "Computer Science"},
    {"name": "Dr. Jennifer Lee", "email": "jennifer.lee@university.edu", "department": "Computer Science"},
    {"name": "Prof. Christopher Brown", "email": "christopher.brown@university.edu", "department": "Computer Science"}
]

# PG Room data (advanced labs and seminar halls)
PG_ROOM_DATA = [
    {"name": "PG Lab 1", "capacity": 30, "type": "Computer Lab"},
    {"name": "PG Lab 2", "capacity": 30, "type": "Computer Lab"},
    {"name": "PG Lab 3", "capacity": 25, "type": "Research Lab"},
    {"name": "PG Lab 4", "capacity": 25, "type": "Research Lab"},
    {"name": "Seminar Hall A", "capacity": 50, "type": "Seminar Hall"},
    {"name": "Seminar Hall B", "capacity": 40, "type": "Seminar Hall"},
    {"name": "Conference Room 1", "capacity": 20, "type": "Conference Room"},
    {"name": "Conference Room 2", "capacity": 20, "type": "Conference Room"},
    {"name": "Thesis Defense Room", "capacity": 15, "type": "Defense Room"},
    {"name": "PG Library", "capacity": 60, "type": "Library"}
]
