from project.main_agent import run_agent

def serve(input_text: str):
    return run_agent(input_text)

if __name__ == "__main__":
    demo_input = "John Doe resume: Python, AWS, 3 years experience\n---JD---\nSkills: Python, SQL, AWS"
    print(serve(demo_input))