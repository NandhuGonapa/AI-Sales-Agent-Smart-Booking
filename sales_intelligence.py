# Advanced Sales Intelligence for 10+ Years Experience Sales Person
# This module handles conversations like a seasoned institute sales person

from knowledge_base import COURSE_INFO, FAQS


class SalesIntelligence:
    """
    Friendly and professional institute sales assistant.
    """

    def __init__(self):
        self.experience_level = "10+ years"
        self.style = "friendly_mentor"

    def get_introduction(self):
        return (
            "Hello! My name is python. I am calling from Ten Thousand Coders. "
            "We provide technical training for students who want to build a career in software development. "
            "Would you like to know more about our courses?"
        )

    def get_interest_question(self):
        return (
            "Are you an engineering student, or are you interested "
            "in learning technical skills? Please say yes or no."
        )

    def get_encouragement_response(self):
        return (
            "Great! I am happy to hear that. "
            "We offer practical training, real-time projects, and job-ready skills. "
            "Would you like to know more about our courses?"
        )

    def get_rejection_response(self):
        return (
            "No problem. Thank you for your time. "
            "If you are interested in the future, we will be happy to help you. "
            "All the best for your studies. Goodbye!"
        )

    def get_mid_flow_answer_intro(self, question_type):
        responses = {
            "fees_and_discounts": "That is a good question. Let me explain the course fees.",
            "placement_guarantee": "That is an important question. Let me explain our placement support.",
            "course_timing": "Let me explain the available class schedules.",
            "projects_real": "Good question. Let me explain our practical projects.",
            "prerequisite_skills": "Let me explain the skills you need before joining.",
            "what_is_full_stack": "Let me explain full stack development with a simple example.",
            "salary_expectations": "Let me explain the salary expectations.",
            "placement": "Let me explain our placement assistance."
        }
        return responses.get(question_type, "Let me explain that.")

    def get_after_answer_continuation(self):
        return (
            "I hope that answers your question. "
            "Do you have any other questions?"
        )

    def get_demo_push_message(self, turn_number):
        if turn_number >= 4:
            return (
                "Would you like to attend a free demo class? "
                "You can learn about the course and interact with our trainers. "
                "The demo is free. Would you be interested?"
            )
        return None

    def get_closing_message(self):
        return (
            "It was nice talking to you. "
            "Thank you for your time. "
            "All the best for your future. Goodbye!"
        )

    def get_objection_handler(self, objection_type):
        handlers = {
            "expensive": (
                "I understand your concern about the fees. "
                "Let me explain the course value and available payment options."
            ),
            "time": (
                "I understand that managing time can be difficult. "
                "Let me explain the available class schedules."
            ),
            "doubt": (
                "It is okay to have doubts. "
                "Please tell me your concern so I can help you."
            ),
            "job_guarantee": (
                "We provide placement assistance, but we cannot guarantee a job. "
                "Your skills and interview performance also matter."
            )
        }
        return handlers.get(
            objection_type,
            "I understand your concern. Let me help you with that."
        )

# Create global instance
sales_person = SalesIntelligence()


def get_intro_message():
    return sales_person.get_introduction()


def get_interest_check():
    return sales_person.get_interest_question()


def get_yes_response():
    return sales_person.get_encouragement_response()


def get_no_response():
    return sales_person.get_rejection_response()


def get_answer_intro(q_type):
    return sales_person.get_mid_flow_answer_intro(q_type)


def get_after_answer():
    return sales_person.get_after_answer_continuation()


def get_demo_message(turn):
    return sales_person.get_demo_push_message(turn)


def get_close():
    return sales_person.get_closing_message()


def handle_objection(obj_type):
    return sales_person.get_objection_handler(obj_type)
