

| AI-Based Training and Simulation for Mental Health Providers | ![][image1] |
| :---- | :---- |

## **Situation Appraisal**

CETA Global has spent nearly two decades building a proven, evidence-based mental health treatment system that works across cultures, languages, and low-resource settings. Their Common Elements Treatment Approach (CETA) has trained thousands of providers and paraprofessionals using live simulations and structured protocols backed by research.

They are now converting this training model into an AI-powered simulation platform. The aim is to reduce the current 50-session program to 10 interactive, AI-guided sessions. The first version will use text-based simulations, followed by voice, and eventually avatars.

A working prototype is expected by December for a demo with Google. This is a key milestone. The team wants to move quickly and present something meaningful, while also understanding what’s realistic in the short term.

To get there, they need support in planning, prototyping, and setting up the right evaluation tools. The goal is to build something functional and grounded that clearly demonstrates how the AI system fits into their existing training model.

## **Objectives**

1. **Accelerate Implementation**: Help the team move quickly with clear guidance on AI approach and prototyping – especially in support of the December demo.  
2. **Design for Evaluation**: Set up structured, measurable evaluation tools – including LLM-as-judge methods – that reflect the program’s actual goals and clinical standards.  
3. **Building upon Best Practices**: Establish the right technical patterns from the start: prompt engineering, context engineering, LLM application design, human review, and application evaluation. When relevant, pair with team members to help them build these skills.

## **Value Delivered**

* **Clear Demo Path**: A working prototype that’s realistic, scoped correctly, and aligned with the team’s goals in both the short term and long term.  
* **Stakeholder and Investor Confidence**: The December demo helps show that CETA’s AI approach is grounded, functional, quickly-delivered and aligned with its evidence-based training goals.  
* **Foundation for What Comes Next**: A setup that makes it easier to add voice, avatars, and other advanced features later.

## **Methodology**

We offer three levels of engagement, all based on a retainer model and reassessed monthly to ensure alignment and satisfaction on both sides. You can adjust the level of support up or down as needed.

### **Option 1: Advisory Support Only – 10 hours/month**

* Ongoing AI advisory and technical mentorship  
* Help assess requirements, design the AI strategy, and provide regular feedback to keep the implementation team on track

### **Option 2: Hands-On Development – 10 hours/week**

* Hands-on development of AI-focused components (excluding integration work)  
* Pairing and coaching where appropriate to build in-house capability

### **Option 3: Embedded Support – 20 hours/week**

* Accelerated delivery of AI-driven components  
* More involved in integration as needed while remaining focused on AI logic and evaluation systems

In all cases, I recommend beginning the engagement with a lightweight AI assessment reviewing product direction (focusing on feasibility), technical approach, and evaluation processes.

**I've added an appendix with notes on how I'm currently thinking about the product and technical approach.**

## **Joint Accountabilities**

**CETA Global will:**

* Provide access to relevant team members and materials  
* Allocate time for regular working sessions and reviews  
* Offer timely feedback on prototypes and recommendations  
* Assign a primary point of contact for coordination

**John Berryman / Arcturus Labs will:**

* Maintain confidentiality and sign NDAs as needed  
* Provide timely, actionable advice and technical input  
* Share relevant resources and documentation  
* Bring in external collaborators (e.g. audio/video AI, psychology) if helpful  
* Stay aligned with project goals and timelines

## **Terms and Conditions**

* **Option 1 (Advisory Only)** – $2,000/month  
* **Option 2 (Hands-On Development)** – $6,000/month  
* **Option 3 (Embedded Support)** – $11,000/month

All pricing is monthly and paid up front. This is a month-to-month engagement. Either party may end or change the engagement by not renewing the next invoice – no long-term commitment required. Out of professional courtesy, both parties agree to provide at least two weeks’ notice when possible.

---

## **Appendix: Implementation Thoughts**

Here are my current thoughts based on what I know so far. These are working notes – nothing here is locked in. Just sharing how I think through the shape of a project like this.

### **The overall system**

* The core idea is a training program where:  
  * An AI-powered virtual client holds a simulated therapy session with a student.  
  * A judge evaluates how well the student performs.  
  * A teacher provides feedback and guidance.  
  * A final assessment determines if the student is ready.  
* Project priorities:  
  * Deliver a working system quickly.  
  * Provide clear evidence that the system's training methods are effective.  
  * Build a platform that can be extended to include voice, avatars, deeper evaluation pipelines, and possibly integration with future training modules.

### **Training data**

* There’s a large archive of transcripts and recordings from previous training sessions.  
* Those include grades and evaluations.  
* Ideally, the format of these sessions, grades, and evaluations will align with the new AI-driven setup so we can reuse them for training and eval.

### **Core parts**

#### **1\. Training simulation**

* Initial UX is text-based chat between the student and a virtual client.  
  * A chat window.  
  * Optional case notes or patient background (either on-screen or printed).  
* Virtual client behavior will be defined by its backstory, condition, personality, and goals.  
* The virtual client may need to guide the conversation toward specific goals or events (e.g., trigger points that help evaluate the student). This could be managed by giving the agent an internal "script" or goal map.  
* For evaluation of virtual client quality we'll start with lightweight human review tools to analyze the transcripts and flag issues. This helps us iterate quickly.  
* Extensibility: next steps would be speech-to-text and text-to-speech layers, followed by avatar support. Later, it might make sense to move to a single multimodal model that handles everything end-to-end, though this might require some more rework.

#### **2\. AI session grader (LLM-as-judge)**

* This model will read the transcript and fill out an evaluation form.  
* Ideally, we'll have labeled examples to train against – real training transcripts plus completed training session eval forms.  
* We can break the automated evaluation process into steps or workflows that are easier to align with training data.  
* Alignment is critical – this model should make the same decisions a human evaluator would. We’ll treat the real training transcripts and grades as a "gold set" to measure against.  
* We'll also build human review tools to look at where the judge gets it wrong and annotate those cases.  
* If the session grader's evaluations include subjective commentary, then we will need a second layer – a judge-of-the-judge – to ensure that this commentary is appropriate.

#### **3\. AI teacher**

* Gives feedback to the student based on their performance.  
* Could be:  
  * A written report.  
  * An interactive follow-up conversation.  
* Optional variant: embed the teacher into the training simulation, pausing the session to provide real-time feedback. This could be useful, but is more complex to build and reason about and higher latency.

#### **4\. Final assessment**

* After several sessions, we’ll need to roll up a final score for the student.  
* Likely a mix of stats and heuristics. Might use an LLM here, depending on how the data looks.

#### **5\. Evidence of effectiveness**

* Show that the grading system works:  
  * Does the AI judge align well with human raters?  
  * Possibly track inter-rater reliability (how much agreement there is among humans) to define the upper bound.  
* Show that students improve:  
  * Use human judgment and AI grading to track gains across training sessions.

### **Implementation concerns**

Still weighing options between building from scratch and using a framework like LangGraph (which has been surprisingly not bad in recent work).

[image1]: <data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAADoAAABFCAIAAACUrWJrAAAD+UlEQVR4XuWYvWsVQRTF8x8sfoIxxoAfAcHCRgvRKH6AWKS00FJsRGysYmEU0ghBMGJjIaiFhShqY6OFICGihYrGwmghfiEodpqXx7rOvJ3MnnNndmb35ZGYwyle5px7748kELEr6d6+gNzFT/WdKvF7fS963B8/fy0kXM06R8SLG9dmnQviRYyLpErLewe4WdlzjpsGfINDOtoRuPr2sRPnOLILLG7yID+KjsBNvHuRsSju8yy/s+NwPS7iobhvPN1olHaM24NbZJPFUzDLEXse4Xo6xm3Ate95NDQ8Fji1bvNBvqLdOdxUffPwqUxwq9O4gVN8RbsuLt5RKo1cGzgFzyNcjti1cC2MgkJSXsL72e3HjSrYNX5nV8e9eetBEaMlu4OZ0oq1u2BVGsaa1MFFCqVqNX5xeV7ghrsiLt5XunP/ETcn377HnhI3Q9xOXK5VKPtdBRcv5+Kmp//7zzQ3S902XK7VHBH9v+PiTaUlPTvszsj5K4GDXPO7PbhiR3wE8X6/43DxWi6xBo8zM83iUEt8xeM24PrTtKzAVzyOwM1+QfGUEtQCIyM+5HEELt5R4ppp8nvUEtEyrrgCjyhxzTT5PWqJaMQ9M3JZ3GItn9XUh4+8sdS4RYlrohFXm+dxvRIPBtreELVKxgV/+frdHLCl0/GJFzwS7qPHh7NVt+89hHez33YQLmIqccSDgRbHs5fXk+/gsS5u5qVrCn+BbesfC6+yP8Bn49GL1+AlCcHVu1jcDBw04jIvAVfE5Zr24KGTV6/fzf4tiwMOwRVeCC7BLS6flSms3rgPsxjxLWawXQXXn8YKtjGDbR/uqaHR4uaWdIqvNWQuZp97+vczibEPF7cqNZtNV+SS3edZvsgkxtG4rneP7BHYLJ5jEmMnrhkGeSKXYIRv8UVOteNws/c3k1P4WiazkK+4znFBW8aFYSMxevzkOT4VxfsDb7EjcC9cuiFG+lGMtGBzyK2UatoC7rLenTiqlEV9mw7ga753Zd8uDHIlZb+XdmrEtUTExblcYmT+hwEDJXFn1EVwKK4rqjAVeDGVmoiLE7l02r1hr/guDroiuCh2jKAWhJv9NXalrkHXux2NP31pvsRSLlPWLuA2GjNYVzIFDPLo0+dv4nvm02fHXJFe6FmeaeLZK7tfwMVuLlfBM2ve/bieDUZ2pxzXU3BF9vvWgcN2BCkYmlp2YRYXW7lc6+CSnXoiMRVrtkyhBNe1iy/ZBY5CxjP3bxm0a0am0MLFPJe9CzO6inFZAVKxY6TTWrgpnYxKuSB2tHT6D3fb7iMYKvGuzhg5lFat35NoXExy8aLOGDlyJR5c3tJJI41S9t6Fb7l4RSeNNLn+Ag0NtB4kiIGYAAAAAElFTkSuQmCC>