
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

    const totalStudents = passCount + failCount;
    const passRate = totalStudents
        ? ((passCount / totalStudents) * 100).toFixed(1)
        : 0;

    // Global Chart Defaults
    Chart.defaults.font.family = "'Inter', Arial, sans-serif";
    Chart.defaults.font.size = 12;
    Chart.defaults.color = "#77758b";

    // Common Chart Options
    const commonOptions = {
        responsive: true,
        maintainAspectRatio: false,
        plugins: {
            legend: {
                labels: {
                    usePointStyle: true,
                    padding: 20,
                    font: {
                        weight: "600"
                    }
                }
            }
        }
    };

    // 1. Student Performance Distribution
    const gradeCanvas = document.getElementById("gradeChart");

    if (gradeCanvas) {
        new Chart(gradeCanvas, {
            type: "bar",

            data: {
                labels: Object.keys(gradeData),

                datasets: [{
                    label: "Number of Students",
                    data: Object.values(gradeData),

                    backgroundColor: [
                        "#7c3aed",
                        "#9060ed",
                        "#a78bfa",
                        "#c4b5fd",
                        "#ddd6fe"
                    ],

                    borderRadius: 9,
                    borderSkipped: false,
                    barPercentage: 0.65
                }]
            },

            options: {
                ...commonOptions,

                plugins: {
                    ...commonOptions.plugins,
                    legend: {
                        display: false
                    }
                },

                scales: {
                    x: {
                        grid: {
                            display: false
                        },
                        border: {
                            display: false
                        }
                    },

                    y: {
                        beginAtZero: true,
                        ticks: {
                            precision: 0
                        },
                        grid: {
                            color: "#f0eff5"
                        },
                        border: {
                            display: false
                        }
                    }
                }
            }
        });
    }

    // 2. Pass / Fail Prediction Results
    const passCanvas = document.getElementById("passChart");

    if (passCanvas) {
        new Chart(passCanvas, {
            type: "doughnut",

            data: {
                labels: ["Pass", "Fail"],

                datasets: [{
                    data: [passCount, failCount],

                    backgroundColor: [
                        "#16a34a",
                        "#f97316"
                    ],

                    borderWidth: 0,
                    hoverOffset: 8,
                    spacing: 4
                }]
            },

            options: {
                ...commonOptions,

                cutout: "76%",

                plugins: {
                    legend: {
                        position: "bottom",
                        labels: {
                            usePointStyle: true,
                            padding: 20
                        }
                    },

                    tooltip: {
                        callbacks: {
                            label: function (context) {
                                const value = context.raw;
                                const percentage = totalStudents
                                    ? (value / totalStudents * 100).toFixed(1)
                                    : 0;

                                return `${context.label}: ${value} (${percentage}%)`;
                            }
                        }
                    }
                }
            },

            plugins: [{
                id: "centerText",

                afterDraw(chart) {
                    const { ctx, chartArea } = chart;

                    if (!chartArea) return;

                    const centerX = (chartArea.left + chartArea.right) / 2;
                    const centerY = (chartArea.top + chartArea.bottom) / 2;

                    ctx.save();

                    ctx.textAlign = "center";
                    ctx.textBaseline = "middle";

                    ctx.font = "800 27px Inter, Arial";
                    ctx.fillStyle = "#292044";
                    ctx.fillText(`${passRate}%`, centerX, centerY - 8);

                    ctx.font = "12px Inter, Arial";
                    ctx.fillStyle = "#88869a";
                    ctx.fillText("Pass Rate", centerX, centerY + 17);

                    ctx.restore();
                }
            }]
        });
    }

    // 3. Average Grade by Study Time
    const studyCanvas = document.getElementById("studyChart");

    if (studyCanvas) {
        new Chart(studyCanvas, {
            type: "bar",

            data: {
                labels: Object.keys(studyData).map(
                    level => "Level " + level
                ),

                datasets: [{
                    label: "Average Final Grade",
                    data: Object.values(studyData),

                    backgroundColor: "#8050e8",
                    borderRadius: 8,
                    borderSkipped: false,
                    barPercentage: 0.55
                }]
            },

            options: {
                ...commonOptions,

                plugins: {
                    ...commonOptions.plugins,
                    legend: {
                        display: false
                    }
                },

                scales: {
                    x: {
                        grid: {
                            display: false
                        },
                        border: {
                            display: false
                        }
                    },

                    y: {
                        beginAtZero: true,
                        grid: {
                            color: "#f0eff5"
                        },
                        border: {
                            display: false
                        }
                    }
                }
            }
        });
    }

    // 4. Gender Distribution
    const genderCanvas = document.getElementById("genderChart");

    if (genderCanvas) {
        new Chart(genderCanvas, {
            type: "doughnut",

            data: {
                labels: Object.keys(genderData).map(gender =>
                    gender === "M" ? "Male" :
                    gender === "F" ? "Female" : gender
                ),

                datasets: [{
                    data: Object.values(genderData),

                    backgroundColor: [
                        "#8050e8",
                        "#c4b5fd"
                    ],

                    borderWidth: 0,
                    hoverOffset: 8,
                    spacing: 4
                }]
            },

            options: {
                ...commonOptions,
                cutout: "65%",

                plugins: {
                    legend: {
                        position: "bottom",
                        labels: {
                            usePointStyle: true,
                            padding: 20
                        }
                    }
                }
            }
        });
    }

});
