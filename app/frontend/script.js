const resumeInput = document.getElementById("resume");
const fileName = document.getElementById("fileName");

const analyzeBtn = document.getElementById("analyzeBtn");
const loading = document.getElementById("loading");
const results = document.getElementById("results");


// ==========================================
// PDF FILE SELECTION
// ==========================================

resumeInput.addEventListener("change", function () {

    if (resumeInput.files.length === 0) {
        fileName.textContent = "No file selected";
        return;
    }

    const file = resumeInput.files[0];

    console.log("Selected file:", file);

    // Check PDF
    if (file.type !== "application/pdf") {

        alert("Please select a PDF file.");

        resumeInput.value = "";
        fileName.textContent = "No file selected";

        return;
    }

    // Check file size - 10 MB
    const maxSize = 10 * 1024 * 1024;

    if (file.size > maxSize) {

        alert("PDF size must be less than 10 MB.");

        resumeInput.value = "";
        fileName.textContent = "No file selected";

        return;
    }

    // Show selected filename
    fileName.textContent = file.name;

});


// ==========================================
// ANALYZE BUTTON
// ==========================================

analyzeBtn.addEventListener("click", async function () {

    const resume = resumeInput.files[0];

    const jobDescription =
        document
            .getElementById("jobDescription")
            .value
            .trim();


    // Check resume
    if (!resume) {

        alert("Please upload your resume PDF.");

        return;
    }


    // Check job description
    if (!jobDescription) {

        alert("Please paste the job description.");

        return;
    }


    // ======================================
    // CREATE FORM DATA
    // ======================================

    const formData = new FormData();

    formData.append(
        "file",
        resume
    );

    formData.append(
        "job_description",
        jobDescription
    );


    // ======================================
    // SHOW LOADING
    // ======================================

    loading.classList.remove("hidden");

    results.classList.add("hidden");

    analyzeBtn.disabled = true;

    analyzeBtn.textContent = "Analyzing...";


    try {

        console.log("Sending resume to backend...");


        // ==================================
        // SEND TO FASTAPI
        // ==================================

        const response = await fetch(
            "/analyze-resume",
            {
                method: "POST",
                body: formData
            }
        );


        const data = await response.json();


        console.log(
            "Backend response:",
            data
        );


        // ==================================
        // HANDLE ERROR
        // ==================================

        if (!response.ok) {

            throw new Error(
                data.detail ||
                data.error ||
                "Resume analysis failed."
            );

        }


        // ==================================
        // DISPLAY RESULTS
        // ==================================

        displayResults(data);


    } catch (error) {

        console.error(
            "Analysis Error:",
            error
        );

        alert(
            "Something went wrong:\n\n" +
            error.message
        );

    } finally {

        loading.classList.add("hidden");

        analyzeBtn.disabled = false;

        analyzeBtn.textContent =
            "Analyze My Career";

    }

});


// ==========================================
// DISPLAY RESULTS
// ==========================================

function displayResults(data) {

    console.log(
        "Displaying results:",
        data
    );

    // Career intelligence data
    const intelligence =
        data.career_intelligence || {};

    // Job analysis data
    const analysis =
        data.job_analysis || {};

    // Skill demand
    displaySkillDemand(
        intelligence.skill_demand || []
    );


    // ======================================
    // SCORES
    // ======================================

    const skillScore =
        Number(analysis.skill_match) || 0;

    const semanticScore =
        Number(analysis.semantic_match) || 0;

    const finalScore =
        Number(analysis.final_match) || 0;


    document.getElementById(
        "skillScore"
    ).textContent =
        `${skillScore.toFixed(1)}%`;


    document.getElementById(
        "semanticScore"
    ).textContent =
        `${semanticScore.toFixed(1)}%`;


    document.getElementById(
        "finalScore"
    ).textContent =
        `${finalScore.toFixed(1)}%`;


    document.getElementById(
        "finalScoreCard"
    ).textContent =
        `${finalScore.toFixed(1)}%`;


    // ======================================
    // PROGRESS BARS
    // ======================================

    document.getElementById(
        "skillProgress"
    ).style.width =
        `${skillScore}%`;


    document.getElementById(
        "semanticProgress"
    ).style.width =
        `${semanticScore}%`;


    document.getElementById(
        "finalProgress"
    ).style.width =
        `${finalScore}%`;


    // ======================================
    // SKILLS
    // ======================================

    displaySkills(
        "matchedSkills",
        analysis.matched_skills || []
    );


    displaySkills(
        "missingSkills",
        analysis.missing_skills || []
    );


    // ======================================
    // SUMMARY
    // ======================================

    const summary =
        data.resume_summary ||
        generateSummary(
            skillScore,
            semanticScore,
            finalScore
        );


    document.getElementById(
        "resumeSummary"
    ).textContent = summary;


    // ======================================
    // SKILL PRIORITY
    // ======================================

    displaySkillPriority(
        analysis.missing_skills || []
    );


    // ======================================
    // CAREER ROLES
    // ======================================

    displayRoles(
        data.career_recommendations || []
    );

    // ======================================
    // CAREER READINESS
    // ======================================

    const readinessScore =
        Number(
            intelligence.readiness_score
        ) || 0;


    document.getElementById(
        "readinessScore"
    ).textContent =
        `${readinessScore.toFixed(1)}%`;


    document.getElementById(
        "readinessLevel"
    ).textContent =
        intelligence.readiness_level ||
        "Not available";


    // ======================================
    // LEARNING ROADMAP
    // ======================================

    displayLearningRoadmap(
        analysis.missing_skills || []
    );


    // ======================================
    // SHOW RESULTS
    // ======================================

    results.classList.remove(
        "hidden"
    );


    results.scrollIntoView({
        behavior: "smooth"
    });

}

// ==========================================
// DISPLAY SKILLS
// ==========================================

function displaySkills(
    elementId,
    skills
) {

    const container =
        document.getElementById(
            elementId
        );


    container.innerHTML = "";


    if (
        !skills ||
        skills.length === 0
    ) {

        container.innerHTML =
            "<span>No skills found.</span>";

        return;

    }


    skills.forEach(function (skill) {

        const element =
            document.createElement("span");


        element.className =
            "skill";


        element.textContent =
            skill;


        container.appendChild(
            element
        );

    });

}


// ==========================================
// DISPLAY CAREER ROLES
// ==========================================

function displayRoles(roles) {

    const container =
        document.getElementById(
            "careerRoles"
        );


    container.innerHTML = "";


    if (
        !roles ||
        roles.length === 0
    ) {

        container.innerHTML =
            "<p>No role recommendations available.</p>";

        return;

    }


    roles.forEach(function (role) {

        const element =
            document.createElement("div");


        element.className =
            "role";


        element.innerHTML = `
            <span class="role-name">
                ${role.role}
            </span>

            <span class="role-score">
                ${role.score}%
            </span>
        `;


        container.appendChild(
            element
        );

    });

}

function generateSummary(
    skillScore,
    semanticScore,
    finalScore
) {

    if (finalScore >= 80) {

        return (
            "Your resume shows a strong alignment " +
            "with this role. You already have most " +
            "of the important technical skills."
        );

    }


    if (finalScore >= 60) {

        return (
            "Your profile has a good foundation " +
            "for this role, but strengthening " +
            "some missing skills could significantly " +
            "improve your job readiness."
        );

    }


    return (
        "Your current profile has some relevant " +
        "skills, but there is a significant gap " +
        "between your resume and this job. " +
        "Focus on the recommended learning roadmap."
    );

}

function displaySkillPriority(skills) {

    const container =
        document.getElementById(
            "skillPriority"
        );


    container.innerHTML = "";


    if (!skills.length) {

        container.innerHTML =
            "<p>No major skill gaps detected 🎉</p>";

        return;

    }


    skills.forEach(
        (skill, index) => {

            let priority;

            if (index < 2) {

                priority = "HIGH";

            } else if (index < 5) {

                priority = "MEDIUM";

            } else {

                priority = "LOW";

            }


            const item =
                document.createElement(
                    "div"
                );


            item.className =
                "priority-item";


            item.innerHTML = `

                <div class="priority-left">

                    <div class="priority-number">
                        ${index + 1}
                    </div>

                    <strong>
                        ${skill}
                    </strong>

                </div>

                <span class="priority-badge">
                    ${priority}
                </span>

            `;


            container.appendChild(item);

        }
    );

}

function displayLearningRoadmap(skills) {

    const container =
        document.getElementById(
            "learningRoadmap"
        );


    container.innerHTML = "";


    if (!skills.length) {

        container.innerHTML =
            "<p>Your current skill set is looking strong. Keep building projects! 🚀</p>";

        return;

    }


    const roadmap =
        skills.slice(0, 5);


    roadmap.forEach(
        (skill, index) => {

            const item =
                document.createElement(
                    "div"
                );


            item.className =
                "roadmap-item";


            item.innerHTML = `

                <div class="roadmap-number">
                    ${index + 1}
                </div>

                <div class="roadmap-content">

                    <strong>
                        Learn ${skill}
                    </strong>

                    <span>
                        Add this skill to improve
                        your job compatibility.
                    </span>

                </div>

            `;


            container.appendChild(item);

        }
    );

}

function displayRoles(roles) {

    const container =
        document.getElementById(
            "careerRoles"
        );


    container.innerHTML = "";


    if (!roles.length) {

        container.innerHTML =
            "<p>No career recommendations available.</p>";

        return;

    }


    roles.forEach(
        (role) => {

            const element =
                document.createElement(
                    "div"
                );


            element.className =
                "role";


            const score =
                Number(role.score) || 0;


            element.innerHTML = `

                <div class="role-info">

                    <span class="role-name">
                        ${role.role}
                    </span>

                    <span class="role-description">
                        Recommended based on your
                        current skill profile
                    </span>

                </div>

                <span class="role-score">
                    ${score.toFixed(1)}%
                </span>

            `;


            container.appendChild(
                element
            );

        }
    );

}




function displaySkillDemand(
    skillDemand
) {

    const container =
        document.getElementById(
            "skillPriority"
        );


    container.innerHTML = "";


    if (!skillDemand.length) {

        container.innerHTML =
            "<p>No significant skill gaps detected 🎉</p>";

        return;

    }


    skillDemand.forEach(
        (item, index) => {

            const element =
                document.createElement(
                    "div"
                );


            element.className =
                "priority-item";


            element.innerHTML = `

                <div class="priority-left">

                    <div class="priority-number">
                        ${index + 1}
                    </div>

                    <div>

                        <strong>
                            ${item.skill}
                        </strong>

                        <small>
                            ${item.category}
                            •
                            ${item.learning_level}
                        </small>

                    </div>

                </div>

                <strong>
                    ${item.demand}/100
                </strong>

            `;


            container.appendChild(
                element
            );

        }
    );

}