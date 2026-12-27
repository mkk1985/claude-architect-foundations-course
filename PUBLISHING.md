# Publishing as a GitHub course

1. Extract the ZIP, open the course folder, run the tests, and read all the lessons.
2. Create an empty GitHub repository, suggested name: `claude-architect-foundations-course`. Choose public only when authorized; do not add a remote README on creation.
3. This course is distributed under Apache License 2.0. Preserve the LICENSE and NOTICE when redistributing.
4. At the extracted repository root (replace YOUR-USERNAME):
   ```bash
   git init
   git add .
   git status --short
   git commit -m "Publish independent Claude architecture foundations course"
   git branch -M main
   git remote add origin https://github.com/YOUR-USERNAME/claude-architect-foundations-course.git
   git push -u origin main
   ```
5. In GitHub, check Actions > Offline tests. Add topics: `claude`, `agentic-ai`, `mcp`, `ai-architecture`, `python`, `learning`. Pin the course on your profile.
6. If adding inside an existing course repository instead, copy the folder into a new course subdirectory; adapt workflow path and update the existing index through a pull request. Do not overwrite existing files.

Do not brand the course as official Anthropic training. Update SOURCES.md whenever reviewing a changed blueprint or SDK.
