# main.py
from pyscript import display
import js

class StudentGradeCalculator:
    def __init__(self):
        self.subjects = [
            "Mathematics", 
            "Science", 
            "English", 
            "Filipino", 
            "ICT", 
            "PE",
        ]
        self.units = (3, 3, 3, 3, 3, 3)

    def calculate_gwa(self, grades):
        """
        Calculate the General Weighted Average (GWA)
        
        Args:
            grades (list): List of dictionaries containing subject, units, and grade
        
        Returns:
            float: The calculated GWA
        """
        total_units = 0
        total_weighted_grade = 0
        
        for grade_info in grades:
            total_units += grade_info['units']
            total_weighted_grade += grade_info['grade'] * grade_info['units']
        
        if total_units == 0:
            return 0
        
        return total_weighted_grade / total_units

    def get_remarks(self, grade):
        """
        Determine if the student passed or failed based on grade
        
        Args:
            grade (float): The grade to evaluate
        
        Returns:
            str: "Passed" if grade >= 75, otherwise "Failed"
        """
        return "Passed" if grade >= 75 else "Failed"

    def display_student_info(self, student_data):
        """
        Display student information using PyScript display
        
        Args:
            student_data (dict): Dictionary containing student information
        """
        html_content = f"""
        <div class="alert alert-info">
            <h4>Student Information</h4>
            <p><strong>Name:</strong> {student_data['firstName']} {student_data['lastName']}</p>
            <p><strong>Student ID:</strong> {student_data.get('studentId', 'N/A')}</p>
        </div>
        """
        display(html_content, target="studentInfo")

    def display_grade_summary(self, grades):
        """
        Display a summary of all grades using PyScript display
        
        Args:
            grades (list): List of dictionaries containing subject, units, and grade
        """
        table_rows = ""
        for grade_info in grades:
            subject = grade_info['subject']
            units = grade_info['units']
            grade = grade_info['grade']
            remarks = self.get_remarks(grade)
            
            table_rows += f"""
            <tr>
                <td>{subject}</td>
                <td>{units}</td>
                <td>{grade:.2f}</td>
                <td>{remarks}</td>
            </tr>
            """
        
        html_content = f"""
        <div class="table-responsive mt-3">
            <table class="table table-striped">
                <thead class="table-dark">
                    <tr>
                        <th>Subject</th>
                        <th>Units</th>
                        <th>Grade</th>
                        <th>Remarks</th>
                    </tr>
                </thead>
                <tbody>
                    {table_rows}
                </tbody>
            </table>
        </div>
        """
        display(html_content, target="gradesTable")

    def display_gwa(self, gwa):
        """
        Display the General Weighted Average using PyScript display
        
        Args:
            gwa (float): The calculated GWA
        """
        status = "PASSED" if gwa >= 75 else "FAILED"
        alert_type = "success" if gwa >= 75 else "danger"
        
        html_content = f"""
        <div class="alert alert-{alert_type} mt-3">
            <h5>General Weighted Average (GWA): {gwa:.2f}</h5>
            <p class="mb-0">Status: {status}</p>
        </div>
        """
        display(html_content, target="gwaResult")

    def process_grades(self, student_data, grades):
        """
        Process and display all grade information
        
        Args:
            student_data (dict): Student information
            grades (list): List of grade dictionaries
        """
        # Clear previous results
        display("", target="studentInfo")
        display("", target="gradesTable")
        display("", target="gwaResult")
        
        # Calculate and display results
        gwa = self.calculate_gwa(grades)
        self.display_student_info(student_data)
        self.display_grade_summary(grades)
        self.display_gwa(gwa)


class SchoolClubs:
    def __init__(self):
        # Define club members
        self.ict_club = {
            "Alex Johnson", "Bella Davis", "Carlos Rodriguez", 
            "Diana Smith", "Ethan Williams", "Fiona Brown"
        }
        self.english_club = {
            "Carlos Rodriguez", "Diana Smith", "George Miller", 
            "Hannah Wilson", "Ian Moore", "Julia Taylor"
        }
    
    def perform_set_operations(self):
        """Perform all required set operations on club members"""
        # a. Students involved in at least one club
        any_club = self.ict_club.union(self.english_club)
        
        # b. Students who belong to both clubs
        both_clubs = self.ict_club.intersection(self.english_club)
        
        # c. Students only in the first club
        only_ict = self.ict_club.difference(self.english_club)
        
        # d. Students only in the second club
        only_english = self.english_club.difference(self.ict_club)
        
        # e. Students who are in exactly one club
        exactly_one = self.ict_club.symmetric_difference(self.english_club)
        
        return {
            "any_club": any_club,
            "both_clubs": both_clubs,
            "only_ict": only_ict,
            "only_english": only_english,
            "exactly_one": exactly_one
        }
    
    def display_members(self, member_set, element_id, title):
        """Display club members in a formatted list"""
        if not member_set:
            html_content = f"<p>No members found.</p>"
        else:
            member_list = "".join([f'<li class="list-group-item">{member}</li>' 
                                 for member in sorted(member_set)])
            html_content = f"""
            <div class="set-operation">
                <div class="set-title">{title} ({len(member_set)} members)</div>
                <ul class="list-group club-member-list">
                    {member_list}
                </ul>
            </div>
            """
        display(html_content, target=element_id)
    
    def display_all_club_info(self):
        """Display all club information and set operations"""
        # Display individual club members
        self.display_members(self.robotics_club, "ictMembers", "ICT Club Members")
        self.display_members(self.art_club, "englishMembers", "English Club Members")
        
        # Perform and display set operations
        operations = self.perform_set_operations()
        
        self.display_members(operations["any_club"], "anyClub", 
                           "Students in at least one club")
        self.display_members(operations["both_clubs"], "bothClubs", 
                           "Students in both clubs")
        self.display_members(operations["only_ict"], "onlyIct", 
                           "Students only in ICT Club")
        self.display_members(operations["only_art"], "onlyEnglish", 
                           "Students only in English Club")
        self.display_members(operations["exactly_one"], "exactlyOne", 
                           "Students in exactly one club")


class SchoolWebsite:
    def __init__(self):
        self.grade_calculator = StudentGradeCalculator()
        self.clubs = SchoolClubs()
        self.current_section = "home"
    
    def show_section(self, section_name):
        """Change the visible section of the website"""
        self.current_section = section_name
        
        # Update active navigation
        js.document.querySelectorAll('.nav-link').forEach(lambda link: link.classList.remove('active'))
        
        # Show clubs information when clubs section is selected
        if section_name == "clubs":
            self.clubs.display_all_club_info()
    
    def calculate_grades(self, student_data, grades):
        """Calculate and display grades using the grade calculator"""
        self.grade_calculator.process_grades(student_data, grades)
    
    def get_sample_data(self):
        """Return sample data for demonstration"""
        return {
            'student_data': {
                'firstName': 'Vada',
                'lastName': 'Agena',
                'studentId': '101250071',
            },
            'grades': [
                {'subject': 'Mathematics', 'units': 3, 'grade': 91.5},
                {'subject': 'Science', 'units': 3, 'grade': 92.0},
                {'subject': 'English', 'units': 3, 'grade': 95.5},
                {'subject': 'Filipino', 'units': 3, 'grade': 87.0},
                {'subject': 'ICT', 'units': 3, 'grade': 88.0},
                {'subject': 'PE', 'units': 3, 'grade': 94.0},
            ]
        }


# Create global instance
school_website = SchoolWebsite()

# Example usage function
def run_example():
    """Run an example calculation with sample data"""
    sample_data = school_website.get_sample_data()
    school_website.calculate_grades(
        sample_data['student_data'], 
        sample_data['grades']
    )

# Initialize clubs display when the module loads
school_website.clubs.display_all_club_info()

# Display welcome message
display("""
<div class="alert alert-success">
    <h4>Welcome to Fabulosa Academy Website!</h4>
    <p class="mb-0">Use the navigation menu to explore different sections of our website.</p>
</div>
""", target="welcomeMessage")