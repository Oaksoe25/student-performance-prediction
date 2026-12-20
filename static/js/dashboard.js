
document.addEventListener("DOMContentLoaded", function () {

    // Check Chart.js
    if (typeof Chart === "undefined") {
        console.error("Chart.js library is not loaded.");
        return;
    }

    // Get dashboard data from Flask
    const dataElement = document.getElementById("dashboard-data");

    if (!dataElement) {
        console.error("Dashboard data not found.");
        return;
    }

    const dashboardData = JSON.parse(dataElement.textContent);

    const gradeData = dashboardData.grade_counts;
    const studyData = dashboardData.study_time;
    const genderData = dashboardData.gender_counts;

    const passCount = dashboardData.pass_count;
    const failCount = dashboardData.fail_count;

    // Common chart options
    const commonOptions = {
        responsive: true,
        maintainAspectRatio: false
    };

    // 1. Grade Distribution
    new Chart(document.getElementById("gradeChart"), {
        type: "bar",

        data: {
            labels: Object.keys(gradeData),

            datasets: [{
                label: "Number of Students",
                data: Object.values(gradeData),
                backgroundColor: "#8b5cf6"
            }]
        },

        options: commonOptions
    });


    // 2. Pass vs Fail
    new Chart(document.getElementById("passChart"), {
        type: "doughnut",

        data: {
            labels: ["Pass", "Fail"],

            datasets: [{
                data: [passCount, failCount],
                backgroundColor: ["#8b5cf6", "#f59e0b"]
            }]
        },

        options: commonOptions
    });


    // 3. Average Grade by Study Time
    new Chart(document.getElementById("studyChart"), {
        type: "bar",

        data: {
            labels: Object.keys(studyData).map(
                level => "Level " + level
            ),

            datasets: [{
                label: "Average G3",
                data: Object.values(studyData),
                backgroundColor: "#7c3aed"
            }]
        },

        options: commonOptions
    });


    // 4. Gender Distribution
    new Chart(document.getElementById("genderChart"), {
        type: "pie",

        data: {
            labels: Object.keys(genderData),

            datasets: [{
                data: Object.values(genderData),
                backgroundColor: ["#8b5cf6", "#c4b5fd"]
            }]
        },

        options: commonOptions
    });

});
