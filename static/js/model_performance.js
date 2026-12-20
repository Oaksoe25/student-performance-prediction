
document.addEventListener("DOMContentLoaded", function () {

    // Check Chart.js
    if (typeof Chart === "undefined") {
        console.error("Chart.js library is not loaded.");
        return;
    }

    // Get data from Flask
    const dataElement = document.getElementById("performance-data");

    if (!dataElement) {
        console.error("Model performance data not found.");
        return;
    }

    const performanceData = JSON.parse(dataElement.textContent);

    const passResults = performanceData.pass_results;
    const gradeResults = performanceData.grade_results;


    // Function to create comparison charts
    function createChart(canvasId, data) {

        const canvas = document.getElementById(canvasId);

        if (!canvas) {
            console.error("Chart element not found:", canvasId);
            return;
        }

        new Chart(canvas, {

            type: "bar",

            data: {
                labels: data.map(item => item.Model),

                datasets: [
                    {
                        label: "Test Accuracy",
                        data: data.map(item => item["Test Accuracy"]),
                        backgroundColor: "#8b5cf6"
                    },

                    {
                        label: "Test F1",
                        data: data.map(item => item["Test F1"]),
                        backgroundColor: "#c4b5fd"
                    }
                ]
            },

            options: {
                responsive: true,
                maintainAspectRatio: false,

                scales: {
                    y: {
                        beginAtZero: true,
                        max: 1
                    }
                }
            }

        });
    }


    // Pass/Fail comparison
    createChart("passChart", passResults);

    // Grade prediction comparison
    createChart("gradeChart", gradeResults);

});
