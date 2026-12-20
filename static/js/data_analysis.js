
document.addEventListener("DOMContentLoaded", function () {

    // =================================
    // LOAD DATA FROM FLASK
    // =================================

    const dataElement = document.getElementById("analysis-data");

    if (!dataElement) {
        console.error("Analysis data not found.");
        return;
    }

    const data = JSON.parse(dataElement.textContent);

    // =================================
    // CHART DEFAULT SETTINGS
    // =================================

    Chart.defaults.font.family = "Inter, Arial, sans-serif";
    Chart.defaults.color = "#777187";

    const purple = "#7544d5";
    const green = "#36a875";
    const orange = "#f39b53";
    const blue = "#5b8def";

    // =================================
    // 1. GRADE PROGRESSION
    // =================================

    new Chart(
        document.getElementById("gradeProgressionChart"),
        {
            type: "bar",

            data: {
                labels: data.grade_progression.labels,

                datasets: [{
                    label: "Average Grade",

                    data: data.grade_progression.values,

                    backgroundColor: [
                        "#c9b3ff",
                        "#a98bea",
                        purple
                    ],

                    borderRadius: 8,
                    barThickness: 55
                }]
            },

            options: {
                responsive: true,
                maintainAspectRatio: false,

                scales: {
                    y: {
                        beginAtZero: true,
                        max: 20,
                        title: {
                            display: true,
                            text: "Average Grade"
                        }
                    }
                }
            }
        }
    );

    // =================================
    // 2. PASS / FAIL DISTRIBUTION
    // =================================

    new Chart(
        document.getElementById("analysisPassChart"),
        {
            type: "doughnut",

            data: {
                labels: Object.keys(data.pass_fail),

                datasets: [{
                    data: Object.values(data.pass_fail),

                    backgroundColor: [
                        green,
                        orange
                    ],

                    borderWidth: 0
                }]
            },

            options: {
                responsive: true,
                maintainAspectRatio: false,

                cutout: "68%",

                plugins: {
                    legend: {
                        position: "bottom"
                    }
                }
            }
        }
    );

    // =================================
    // 3. GENDER DISTRIBUTION
    // =================================

    const genderLabels = Object.keys(data.gender_counts).map(
        gender => {
            if (gender === "M") return "Male";
            if (gender === "F") return "Female";
            return gender;
        }
    );

    new Chart(
        document.getElementById("genderAnalysisChart"),
        {
            type: "pie",

            data: {
                labels: genderLabels,

                datasets: [{
                    data: Object.values(data.gender_counts),

                    backgroundColor: [
                        blue,
                        "#d19bf5"
                    ],

                    borderWidth: 0
                }]
            },

            options: {
                responsive: true,
                maintainAspectRatio: false,

                plugins: {
                    legend: {
                        position: "bottom"
                    }
                }
            }
        }
    );

    // =================================
    // 4. AGE DISTRIBUTION
    // =================================

    new Chart(
        document.getElementById("ageAnalysisChart"),
        {
            type: "bar",

            data: {
                labels: Object.keys(data.age_counts),

                datasets: [{
                    label: "Number of Students",

                    data: Object.values(data.age_counts),

                    backgroundColor: purple,

                    borderRadius: 7
                }]
            },

            options: {
                responsive: true,
                maintainAspectRatio: false,

                scales: {
                    y: {
                        beginAtZero: true
                    },

                    x: {
                        title: {
                            display: true,
                            text: "Student Age"
                        }
                    }
                }
            }
        }
    );

    // =================================
    // 5. STUDY TIME ANALYSIS
    // =================================

    new Chart(
        document.getElementById("studyAnalysisChart"),
        {
            type: "bar",

            data: {
                labels: Object.keys(data.study_analysis).map(
                    level => "Level " + level
                ),

                datasets: [{
                    label: "Average G3 Grade",

                    data: Object.values(data.study_analysis),

                    backgroundColor: "#9670e0",

                    borderRadius: 7
                }]
            },

            options: {
                responsive: true,
                maintainAspectRatio: false,

                scales: {
                    y: {
                        beginAtZero: true,
                        max: 20
                    }
                }
            }
        }
    );

    // =================================
    // 6. ABSENCES ANALYSIS
    // =================================

    const absenceEntries = Object.entries(
        data.absence_analysis
    ).sort((a, b) => Number(a[0]) - Number(b[0]));

    new Chart(
        document.getElementById("absenceAnalysisChart"),
        {
            type: "line",

            data: {
                labels: absenceEntries.map(item => item[0]),

                datasets: [{
                    label: "Average G3 Grade",

                    data: absenceEntries.map(item => item[1]),

                    borderColor: orange,
                    backgroundColor: "rgba(243, 155, 83, 0.12)",

                    fill: true,
                    tension: 0.3,

                    pointRadius: 3
                }]
            },

            options: {
                responsive: true,
                maintainAspectRatio: false,

                scales: {
                    y: {
                        beginAtZero: true,
                        max: 20
                    },

                    x: {
                        title: {
                            display: true,
                            text: "Number of Absences"
                        }
                    }
                }
            }
        }
    );

    // =================================
    // 7. CORRELATION WITH G3
    // =================================

    const correlationEntries = Object.entries(
        data.correlations
    );

    new Chart(
        document.getElementById("correlationChart"),
        {
            type: "bar",

            data: {
                labels: correlationEntries.map(item => item[0]),

                datasets: [{
                    label: "Correlation with G3",

                    data: correlationEntries.map(item => item[1]),

                    backgroundColor: correlationEntries.map(
                        item => item[1] >= 0
                            ? green
                            : orange
                    ),

                    borderRadius: 6
                }]
            },

            options: {
                indexAxis: "y",

                responsive: true,
                maintainAspectRatio: false,

                scales: {
                    x: {
                        min: -1,
                        max: 1,

                        title: {
                            display: true,
                            text: "Pearson Correlation"
                        }
                    }
                }
            }
        }
    );

});
