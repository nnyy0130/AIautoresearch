# Framework Diagram Prompt

**Paper**: TriageFlow: Confidence-Thresholded AI Triage for Administrative Decisions

## Image Generation Prompt

Thinking Process:

1.  **Analyze the Request:**
    *   **Role:** Expert academic figure designer.
    *   **Task:** Generate a detailed text-to-image prompt for a methodology framework/architecture overview diagram.
    *   **Context:** Paper title "TriageFlow: Confidence-Thresholded AI Triage for Administrative Decisions", Research topic "AI in E-government".
    *   **Requirements:**
        *   Academic style (clean, professional, top-tier ML conference).
        *   Color palette: Muted blues (#4477AA), Teals (#44AA99), Warm accents (#CCBB44), Soft purples (#AA3377).
        *   Layout: Left-to-right or top-to-bottom data flow.
        *   Components: Boxes/modules with rounded corners, directional arrows, clear labels.
        *   Information density: High but not cluttered (short labels).
        *   Text on figure: Minimal (component names + key annotations).
        *   Background: White or very light grey.
        *   Style: Vector-art look, flat design with subtle shadows, NO photorealism.
    *   **Output Constraint:** ONLY the prompt text (no markdown headers, no explanations).
    *   **Length:** 150-300 words.

2.  **Drafting the Content:**
    *   Need to describe the flow based on the title and method excerpt (though only the title is provided, I need to infer a standard AI triage architecture: Input -> Processing/Confidence Check -> Decision Routing).
    *   Structure: Start with the overall scene/aspect ratio. Define colors explicitly. Describe components (Input Data, Feature Extraction, Confidence Estimation, Threshold Gate, Action Routing).
    *   Style details: Vector art, flat design, subtle shadows, clean lines.
    *   Text specifics: Minimal labels.

3.  **Refining the Prompt:**
    *   *Subject:* Methodology framework diagram for "TriageFlow".
    *   *Flow:* Input -> Model Processing -> Confidence Score -> Threshold Decision -> Output (Human/AI).
    *   *Colors:* Use hex codes as requested.
    *   *Layout:* Horizontal left-to-right flow.
    *   *Visuals:* Rounded boxes, arrows, clean typography.

4.  **Checking Constraints:**
    *   Word count: Needs to be between 150 and 300 words.
    *   Format: Plain text only (no markdown).
    *   Specificity: Include hex codes, layout direction, component names.

5.  **Drafting the Prompt Text:**
    Create a high-resolution vector-art methodology framework diagram for "TriageFlow". Layout is horizontal left-to-right data flow on a white background with very light grey subtle grid lines. Components include rectangular boxes with rounded corners connected by directional arrows. Style is flat design with minimal drop shadows, resembling top-tier ML conference visuals. Color palette strictly uses muted blues #4477AA for core processing modules, teals #44AA99 for data input stages, warm accents #CCBB44 for critical threshold nodes, and soft purples #AA3377 for administrative output categories. Sequence: Input Administrative Documents, Feature Extraction Module, AI Confidence Estimation Engine, Dynamic Threshold Gate, Decision Routing (Human Review vs Automated Approval). Each box contains only short bold labels in sans-serif font. Key annotations on arrows indicate data transfer rates or decision logic. No photorealism, clean vector lines, professional typography. Ensure high information density without cluttering. Background remains white or very light grey to maximize readability. Aspect ratio 16:9.

6.  **Word Count Check:**
    *   Let's count roughly: ~200 words. Good.
    *   Need to ensure it flows well and hits the "expert" tone.

7.  **Final Polish:**
    *   Make sure hex codes are clear.
    *   Ensure the flow logic matches "TriageFlow".
    *   Remove markdown formatting (bolding might be okay within text, but usually prompts don't need specific markdown syntax unless specified). The instruction says "Output ONLY the prompt text", so I will write it as a continuous string or paragraph without markdown headers.

8.  **Final Review against constraints:**
    *   Academic style? Yes.
    *   Colors included? Yes (#4477AA, #44AA99, #CCBB44, #AA3377).
    *   Layout? Left-to-right.
    *   Components? Rounded corners, arrows, labels.
    *   Density? High but not cluttered.
    *   Text? Minimal.
    *   Background? White/light grey.

## Usage Instructions

1. Copy the prompt above into an AI image generator (DALL-E 3, Midjourney, Ideogram, etc.)
2. Generate the image at high resolution (2048x1024 or similar landscape)
3. Save as `framework_diagram.png` in the same `charts/` folder
4. Insert into the paper's Method section using:
   - LaTeX: `\includegraphics[width=\textwidth]{charts/framework_diagram.png}`
   - Markdown: `![Framework Overview](charts/framework_diagram.png)`
