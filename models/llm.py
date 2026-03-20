def generate_response(prompt, mode="concise"):
    
    prompt = prompt.lower()

    # 🟢 Skills for AI Engineer
    if "skills" in prompt and "ai engineer" in prompt:
        if mode == "concise":
            return "Skills required: Python, Machine Learning, Deep Learning, Data Structures, Mathematics, and problem-solving."
        else:
            return """To become an AI Engineer, you need:

1. Programming – Python, NumPy, Pandas  
2. Machine Learning – supervised & unsupervised learning  
3. Deep Learning – neural networks, TensorFlow/PyTorch  
4. Mathematics – linear algebra, probability, statistics  
5. Data Handling – preprocessing and visualization  
6. Problem-solving and logical thinking  
7. Optional: NLP and Computer Vision"""

    # 🟢 Beginner / starting AI
    elif "beginner" in prompt or "start" in prompt:
        return "To start a career in AI: learn Python, understand Machine Learning basics, practice projects, and gradually move to Deep Learning."

    # 🟢 Career options after BE
    elif "career options" in prompt or "after be" in prompt:
        return "After BE, you can explore roles like AI Engineer, Data Scientist, ML Engineer, Software Developer, or pursue higher studies like MTech or MBA."

    # 🟢 Learning path
    elif "learn" in prompt:
        return "Start with Python, then learn Machine Learning basics, work on projects, and move to Deep Learning."

    # 🟢 Resume improvement
    elif "resume" in prompt:
        return "Improve your resume by adding projects, highlighting technical skills, including internships, and showcasing achievements relevant to AI roles."

    # 🟢 AI vs Data Science comparison
    elif "difference" in prompt:
        return "AI Engineers focus on building intelligent systems, while Data Scientists focus on analyzing data and extracting insights."

    # 🟢 Default fallback
    else:
        return "I can help with career guidance, skills, and learning paths. Please ask a specific question."