import google.generativeai as genai
import os
import re

# Configure Gemini API
API_KEY = "AIzaSyA0xN0TrPX2CfUint2t2rA-b19k6iHKZO4"
genai.configure(api_key=API_KEY)

def generate_code(prompt, tech_stack="nextjs"):
    """Generate code based on user prompt and tech stack"""
    model = genai.GenerativeModel('gemini-2.5-flash')
    
    full_prompt = f"""
    Generate complete, production-ready code for: {prompt}
    Tech Stack: {tech_stack}
    
    Include ALL necessary files with frontend and backend logic.
    Format each file as:
    FILE: path/to/filename.ext
    ```language
    code here
    ```
    
    Include package.json, dependencies, and all required files.
    """
    
    response = model.generate_content(full_prompt)
    return response.text

def parse_and_save_files(generated_code, project_name):
    """Parse generated code and save to files"""
    project_path = os.path.join(os.getcwd(), "generated_projects", project_name)
    os.makedirs(project_path, exist_ok=True)
    
    pattern = r'FILE:\s*([^\n]+)\s*```[^\n]*\n(.*?)```'
    matches = re.findall(pattern, generated_code, re.DOTALL)
    
    for file_path, code in matches:
        file_path = file_path.strip()
        full_path = os.path.join(project_path, file_path)
        os.makedirs(os.path.dirname(full_path), exist_ok=True)
        
        with open(full_path, 'w', encoding='utf-8') as f:
            f.write(code.strip())
    
    return project_path, len(matches)

def main():
    print("=== Code Generator with Gemini API ===")
    print("Type 'exit' to quit\n")
    
    while True:
        user_input = input("What application do you want to develop? ").strip()
        
        if user_input.lower() == 'exit':
            break
        
        if not user_input:
            print("❌ Please describe the application you want to develop.\n")
            continue
        
        tech_stack = input("Tech stack (default: nextjs): ").strip() or "nextjs"
        project_name = input("Project name: ").strip().replace(" ", "-")
        
        if not project_name:
            print("❌ Please provide a project name.\n")
            continue
        
        print("\n🔄 Generating code...\n")
        
        try:
            generated_code = generate_code(user_input, tech_stack)
            project_path, file_count = parse_and_save_files(generated_code, project_name)
            
            print("\n✅ Project generated successfully!\n")
            print(f"📁 Project Location: {project_path}")
            print(f"📄 Files Created: {file_count}\n")
            print("🚀 To run the project:")
            print(f"   cd {project_path}")
            if tech_stack.lower() in ['nextjs', 'react', 'vue', 'angular']:
                print("   npm install")
                print("   npm run dev\n")
            elif tech_stack.lower() == 'python':
                print("   pip install -r requirements.txt")
                print("   python app.py\n")
            else:
                print("   (Check README for instructions)\n")
        except Exception as e:
            print(f"❌ Error: {str(e)}\n")

if __name__ == "__main__":
    main()
