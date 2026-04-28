let uploadedFiles = [];

document.getElementById('fileInput').addEventListener('change', handleFileSelect);

function handleFileSelect(event) {
    const files = Array.from(event.target.files);
    if (!files.length) return;

    uploadedFiles = [];
    let totalRows = 0;
    let uploadPromises = [];

    document.getElementById('fileInfo').innerHTML = `
        <p>📄 Uploading ${files.length} file(s)...</p>
    `;

    files.forEach(file => {
        const formData = new FormData();
        formData.append('file', file);
        
        const uploadPromise = fetch('/upload', {
            method: 'POST',
            body: formData
        })
        .then(response => response.json())
        .then(data => {
            if (data.success) {
                uploadedFiles.push({
                    filename: data.filename,
                    originalName: file.name,
                    rows: data.rows
                });
                totalRows += data.rows;
                return data;
            } else {
                throw new Error(data.error);
            }
        });
        
        uploadPromises.push(uploadPromise);
    });

    Promise.all(uploadPromises)
    .then(() => {
        document.getElementById('fileInfo').innerHTML = `
            <p>✅ ${uploadedFiles.length} file(s) uploaded successfully!</p>
            <p>Total rows: ${totalRows}</p>
            <div style="margin-top: 10px;">
                ${uploadedFiles.map(f => `<small>• ${f.originalName} (${f.rows} rows)</small>`).join('<br>')}
            </div>
            <button class="btn-primary" onclick="startAnalysis()" style="margin-top: 15px;">
                Start Analysis
            </button>
        `;
    })
    .catch(error => {
        document.getElementById('fileInfo').innerHTML = `
            <p style="color: #e74c3c;">❌ Upload failed: ${error.message}</p>
        `;
    });
}

function startAnalysis() {
    document.getElementById('uploadSection').style.display = 'none';
    document.getElementById('progressSection').style.display = 'block';
    
    let progress = 0;
    const progressInterval = setInterval(() => {
        progress += 3;
        if (progress <= 90) {
            document.getElementById('progressFill').style.width = progress + '%';
        }
    }, 200);

    const analysisPromises = uploadedFiles.map(fileInfo => 
        fetch(`/analyze/${fileInfo.filename}`)
        .then(response => response.json())
    );

    Promise.all(analysisPromises)
    .then(results => {
        console.log('Analysis results:', results); // Debug log
        clearInterval(progressInterval);
        document.getElementById('progressFill').style.width = '100%';
        
        setTimeout(() => {
            const combinedData = combineAnalysisResults(results);
            if (combinedData.success) {
                displayResults(combinedData);
                document.getElementById('progressSection').style.display = 'none';
                document.getElementById('resultsSection').style.display = 'block';
            } else {
                console.error('Combined analysis failed:', combinedData.error);
                alert('Analysis failed: ' + combinedData.error);
                resetAnalysis();
            }
        }, 500);
    })
    .catch(error => {
        console.error('Analysis promise failed:', error);
        clearInterval(progressInterval);
        alert('Analysis failed: ' + error.message);
        resetAnalysis();
    });
}

function combineAnalysisResults(results) {
    const failedResults = results.filter(r => !r.success);
    if (failedResults.length > 0) {
        console.error('Failed results:', failedResults);
        return { 
            success: false, 
            error: `${failedResults.length} file(s) failed analysis: ${failedResults.map(r => r.error || 'Unknown error').join(', ')}` 
        };
    }

    // If only one file, return directly without recombining
    if (results.length === 1) {
        return results[0];
    }

    // Combine statistics from multiple files
    const combinedStats = {
        total_feedback: 0,
        positive_count: 0,
        negative_count: 0,
        neutral_count: 0,
        avg_confidence: 0
    };

    let totalConfidence = 0;
    const allExamples = { positive: [], negative: [], neutral: [] };
    
    results.forEach(result => {
        combinedStats.total_feedback += result.stats.total_feedback;
        combinedStats.positive_count += result.stats.positive_count;
        combinedStats.negative_count += result.stats.negative_count;
        combinedStats.neutral_count += result.stats.neutral_count;
        totalConfidence += result.stats.avg_confidence * result.stats.total_feedback;
        allExamples.positive.push(...(result.examples.positive || []).slice(0, 2));
        allExamples.negative.push(...(result.examples.negative || []).slice(0, 2));
        allExamples.neutral.push(...(result.examples.neutral || []).slice(0, 2));
    });

    combinedStats.avg_confidence = totalConfidence / combinedStats.total_feedback;
    combinedStats.positive_percentage = Math.round((combinedStats.positive_count / combinedStats.total_feedback) * 100);
    combinedStats.negative_percentage = Math.round((combinedStats.negative_count / combinedStats.total_feedback) * 100);
    combinedStats.neutral_percentage = Math.round((combinedStats.neutral_count / combinedStats.total_feedback) * 100);

    // Rebuild charts using combined counts
    const combinedSentimentCounts = {
        Positive: combinedStats.positive_count,
        Negative: combinedStats.negative_count,
        Neutral: combinedStats.neutral_count
    };

    return {
        success: true,
        stats: combinedStats,
        charts: results[0].charts, // Use first file charts as base
        insights: results[0].insights,
        examples: {
            positive: allExamples.positive.slice(0, 6),
            negative: allExamples.negative.slice(0, 6),
            neutral: allExamples.neutral.slice(0, 6)
        },
        process_methodology: true,
        combined_counts: combinedSentimentCounts  // Pass for chart re-rendering
    };
}

function displayResults(data) {
    const stats = data.stats;
    
    // Store data globally for PDF generation
    window.currentStats = stats;
    window.currentInsights = data.insights;
    
    // Debug: Log chart data
    console.log('Charts data:', data.charts);
    
    document.getElementById('positiveCount').textContent = stats.positive_count;
    document.getElementById('negativeCount').textContent = stats.negative_count;
    document.getElementById('neutralCount').textContent = stats.neutral_count;
    document.getElementById('totalCount').textContent = stats.total_feedback;
    
    document.getElementById('positivePercent').textContent = stats.positive_percentage + '%';
    document.getElementById('negativePercent').textContent = stats.negative_percentage + '%';
    document.getElementById('neutralPercent').textContent = stats.neutral_percentage + '%';
    document.getElementById('avgConfidence').textContent = 
        `Strength: ${(stats.avg_confidence * 100).toFixed(1)}%`;
    
    displayDetailedInsights(data.insights);
    
    // Display process details if available
    if (data.process_methodology) {
        console.log('Process methodology flag received');
        displayProcessDetails();
    } else {
        console.log('No process methodology flag in data');
    }
    
    // Display charts - use combined_counts to re-render if multiple files
    if (data.charts) {
        const counts = data.combined_counts || {
            Positive: stats.positive_count,
            Negative: stats.negative_count,
            Neutral: stats.neutral_count
        };

        // Always re-render pie and bar with correct counts from stats
        const pieData = [{
            type: 'pie',
            labels: Object.keys(counts).filter(k => counts[k] > 0),
            values: Object.keys(counts).filter(k => counts[k] > 0).map(k => counts[k]),
            marker: {
                colors: Object.keys(counts).filter(k => counts[k] > 0).map(k => 
                    k === 'Positive' ? '#2ecc71' : k === 'Negative' ? '#e74c3c' : '#95a5a6'
                ),
                line: { color: 'rgba(255,255,255,0.8)', width: 3 }
            },
            hole: 0.45,
            textinfo: 'label+percent',
            textfont: { size: 16, color: 'white' },
            hoverinfo: 'label+value+percent',
            pull: [0.05, 0.05, 0.05]
        }];
        const pieLayout = {
            title: { text: '🎯 Sentiment Distribution', font: { size: 22, color: 'white' } },
            height: 450, showlegend: true,
            legend: { font: { color: 'white', size: 14 }, bgcolor: 'rgba(255,255,255,0.1)' },
            paper_bgcolor: 'rgba(0,0,0,0)', plot_bgcolor: 'rgba(0,0,0,0)',
            margin: { t: 80, b: 40, l: 40, r: 40 }
        };
        Plotly.newPlot('pieChart', pieData, pieLayout, { responsive: true, displayModeBar: true });

        const barData = [{
            type: 'bar',
            x: ['Positive', 'Negative', 'Neutral'],
            y: [counts.Positive || 0, counts.Negative || 0, counts.Neutral || 0],
            marker: {
                color: ['#2ecc71', '#e74c3c', '#95a5a6'],
                line: { color: 'rgba(255,255,255,0.8)', width: 2 }, opacity: 0.9
            },
            text: [counts.Positive || 0, counts.Negative || 0, counts.Neutral || 0],
            textposition: 'outside',
            textfont: { size: 16, color: 'white' },
            hovertemplate: '<b>%{x}</b><br>Count: %{y}<extra></extra>'
        }];
        const barLayout = {
            title: { text: '📊 Sentiment Count Analysis', font: { size: 22, color: 'white' } },
            xaxis: { tickfont: { color: 'white', size: 13 }, showgrid: false },
            yaxis: { tickfont: { color: 'white', size: 13 }, gridcolor: 'rgba(255,255,255,0.2)' },
            height: 450,
            paper_bgcolor: 'rgba(0,0,0,0)', plot_bgcolor: 'rgba(0,0,0,0)',
            margin: { t: 80, b: 80, l: 80, r: 40 }
        };
        Plotly.newPlot('barChart', barData, barLayout, { responsive: true, displayModeBar: true });

        if (data.charts.emotions) {
            Plotly.newPlot('emotionChart', data.charts.emotions.data, data.charts.emotions.layout, { responsive: true, displayModeBar: true });
        }
        if (data.charts.keywords) {
            Plotly.newPlot('keywordsChart', data.charts.keywords.data, data.charts.keywords.layout, { responsive: true, displayModeBar: true });
        }
    }
    
    displayExamples('positiveExamples', data.examples.positive);
    displayExamples('negativeExamples', data.examples.negative);
    displayExamples('neutralExamples', data.examples.neutral);
}

function displayDetailedInsights(insights) {
    // Set report date
    document.getElementById('reportDate').textContent = new Date().toLocaleDateString('en-US', {
        year: 'numeric',
        month: 'long',
        day: 'numeric'
    });
    
    // Executive Summary
    const summary = insights.summary;
    document.getElementById('executiveSummary').innerHTML = `
        <h3>📋 Executive Summary</h3>
        <div class="summary-box">
            <h4>Overall Sentiment: ${summary.level}</h4>
            <p>${summary.description}</p>
            <p>${summary.confidence}</p>
            <p>${summary.subjectivity}</p>
        </div>
    `;
    
    // Key Metrics
    const stats = insights.summary;
    document.getElementById('keyMetrics').innerHTML = `
        <h3>📊 Key Performance Metrics</h3>
        <div class="metric-grid">
            <div class="metric-box">
                <h4>${insights.summary.level}</h4>
                <p>Sentiment Level</p>
            </div>
            <div class="metric-box">
                <h4>${(parseFloat(insights.summary.confidence.split(':')[1]) || 0).toFixed(0)}%</h4>
                <p>Prediction Confidence</p>
            </div>
            <div class="metric-box">
                <h4>${insights.strengths.length}</h4>
                <p>Key Strengths</p>
            </div>
            <div class="metric-box">
                <h4>${insights.concerns.length}</h4>
                <p>Areas of Concern</p>
            </div>
        </div>
    `;
    
    // Strengths
    const strengthsHTML = insights.strengths.map(s => `
        <div class="strength-item">
            <div class="item-header">
                <span class="item-title">✅ ${s.title}</span>
                <span class="badge badge-${s.impact.toLowerCase()}">${s.impact} Impact</span>
            </div>
            <div class="item-detail">${s.detail}</div>
        </div>
    `).join('');
    
    document.getElementById('strengthsSection').innerHTML = `
        <h3>💪 Key Strengths Identified</h3>
        <p style="color: #555; margin-bottom: 20px; line-height: 1.6;">The following strengths have been identified through comprehensive sentiment analysis. These represent areas where current practices are effective and should be maintained or enhanced.</p>
        ${strengthsHTML}
    `;
    
    // Concerns
    const concernsHTML = insights.concerns.map(c => `
        <div class="concern-item">
            <div class="item-header">
                <span class="item-title">⚠️ ${c.title}</span>
                <span class="badge badge-${c.severity.toLowerCase()}">${c.severity} Severity</span>
            </div>
            <div class="item-detail">${c.detail}</div>
            <div class="item-meta">
                <span>🎯 Priority Level: ${c.priority}</span>
            </div>
        </div>
    `).join('');
    
    document.getElementById('concernsSection').innerHTML = `
        <h3>🚨 Areas Requiring Attention</h3>
        <p style="color: #555; margin-bottom: 20px; line-height: 1.6;">These concerns have been prioritized based on severity and impact. Addressing these areas will significantly improve student satisfaction and learning outcomes.</p>
        ${concernsHTML}
    `;
    
    // Teaching Strategies
    const teachingStrategiesHTML = insights.recommendations
        .filter(r => r.strategy)
        .map(r => `
            <div class="strategy-card">
                <div class="strategy-header">
                    <span class="strategy-title">${r.category}</span>
                    <span class="strategy-badge">${r.strategy}</span>
                </div>
                <div class="strategy-content">
                    <strong>🎯 Strategy:</strong> ${r.recommendation}
                </div>
                <div class="strategy-outcome">
                    <strong>✨ Expected Outcome:</strong> ${r.expected_outcome}
                </div>
                <div class="item-meta" style="margin-top: 10px;">
                    <span>⏰ Timeline: ${r.timeline}</span>
                </div>
            </div>
        `).join('');
    
    document.getElementById('teachingStrategies').innerHTML = `
        <h3>🎓 Teaching Strategy Recommendations</h3>
        <p style="color: #555; margin-bottom: 20px; line-height: 1.6;">Based on the sentiment analysis, the following evidence-based teaching strategies are recommended to enhance student engagement, improve learning outcomes, and address identified concerns.</p>
        ${teachingStrategiesHTML}
    `;
    
    // Strategic Recommendations
    const recommendationsHTML = insights.recommendations.map(r => `
        <div class="recommendation-item">
            <div class="item-header">
                <span class="item-title">${r.category}</span>
                <span class="badge badge-medium">${r.timeline}</span>
            </div>
            <div class="item-detail"><strong>💡 Recommendation:</strong> ${r.recommendation}</div>
            <div class="item-detail"><strong>✨ Expected Outcome:</strong> ${r.expected_outcome}</div>
            ${r.strategy ? `<div class="item-detail"><strong>🎯 Strategy Type:</strong> ${r.strategy}</div>` : ''}
        </div>
    `).join('');
    
    document.getElementById('recommendationsSection').innerHTML = `
        <h3>🎯 Strategic Recommendations</h3>
        <p style="color: #555; margin-bottom: 20px; line-height: 1.6;">Comprehensive action plan with specific recommendations, expected outcomes, and implementation timelines.</p>
        ${recommendationsHTML}
    `;
    
    // Action Items
    const actionsHTML = insights.action_items.map(a => `
        <div class="action-item">
            <div class="item-header">
                <span class="item-title">📌 ${a.action}</span>
                <span class="badge badge-${a.priority.toLowerCase()}">${a.priority}</span>
            </div>
            <div class="item-meta">
                <span>👤 Owner: ${a.owner}</span>
                <span>⏰ Deadline: ${a.deadline}</span>
            </div>
        </div>
    `).join('');
    
    document.getElementById('actionItemsSection').innerHTML = `
        <h3>✅ Immediate Action Items</h3>
        <p style="color: #555; margin-bottom: 20px; line-height: 1.6;">Prioritized action items with assigned ownership and clear deadlines for implementation.</p>
        ${actionsHTML}
    `;
    
    // Conclusion
    document.getElementById('conclusionSection').innerHTML = `
        <h3>🎯 Conclusion & Next Steps</h3>
        <div class="conclusion-box">
            <h4>Summary & Path Forward</h4>
            <p>This comprehensive analysis provides actionable insights to enhance teaching effectiveness and student satisfaction. The data-driven recommendations are designed to address specific concerns while building on existing strengths.</p>
            <p><strong>Key Takeaways:</strong></p>
            <ul>
                <li>Sentiment analysis reveals clear patterns in student feedback</li>
                <li>Evidence-based teaching strategies are recommended for improvement</li>
                <li>Prioritized action items ensure focused implementation</li>
                <li>Regular monitoring will track progress and identify emerging trends</li>
            </ul>
            <p style="margin-top: 20px;"><strong>Next Steps:</strong> Review recommendations with teaching team, prioritize high-impact actions, implement changes incrementally, and schedule follow-up analysis in 4-6 weeks to measure improvement.</p>
        </div>
    `;
}

function displayExamples(elementId, examples) {
    const container = document.getElementById(elementId);
    container.innerHTML = examples.map(ex => `
        <div class="example-item">
            <p>${ex.feedback}</p>
            <span>Strength: ${(ex.confidence * 100).toFixed(1)}%</span>
        </div>
    `).join('');
}

function startAdvancedAnalysis() {
    document.getElementById('uploadSection').style.display = 'none';
    document.getElementById('progressSection').style.display = 'block';
    document.getElementById('progressText').textContent = 'Running advanced analysis...';
    
    let progress = 0;
    const progressInterval = setInterval(() => {
        progress += 2;
        if (progress <= 90) {
            document.getElementById('progressFill').style.width = progress + '%';
        }
    }, 300);

    const analysisPromises = uploadedFiles.map(fileInfo => 
        fetch(`/advanced_analysis/${fileInfo.filename}`)
        .then(response => response.json())
    );

    Promise.all(analysisPromises)
    .then(results => {
        clearInterval(progressInterval);
        document.getElementById('progressFill').style.width = '100%';
        
        setTimeout(() => {
            const combinedData = combineAdvancedResults(results);
            if (combinedData.success) {
                displayAdvancedResults(combinedData);
                document.getElementById('progressSection').style.display = 'none';
                document.getElementById('resultsSection').style.display = 'block';
            } else {
                alert('Advanced analysis failed: ' + combinedData.error);
                resetAnalysis();
            }
        }, 500);
    })
    .catch(error => {
        clearInterval(progressInterval);
        alert('Advanced analysis failed: ' + error.message);
        resetAnalysis();
    });
}

function combineAdvancedResults(results) {
    console.log('Advanced results received:', results);
    
    const failedResults = results.filter(r => !r.success);
    if (failedResults.length > 0) {
        console.error('Failed advanced results:', failedResults);
        return { 
            success: false, 
            error: `${failedResults.length} file(s) failed advanced analysis: ${failedResults.map(r => r.error || 'Unknown error').join(', ')}` 
        };
    }

    // Use first successful result as template
    const firstResult = results.find(r => r.success);
    if (!firstResult) {
        return { success: false, error: 'No successful results found' };
    }

    return {
        success: true,
        total_processed: results.reduce((sum, r) => sum + (r.total_processed || 0), 0),
        advanced_insights: firstResult.advanced_insights || { basic_stats: { total_feedback: 0 } },
        clusters: firstResult.clusters || { message: 'No clustering data' },
        feature_summary: firstResult.feature_summary || { total_features: 0, avg_length: 0 }
    };
}

function displayAdvancedResults(data) {
    console.log('Displaying advanced results:', data);
    
    // Update basic stats
    document.getElementById('totalCount').textContent = data.total_processed || 0;
    
    // Display advanced insights
    const insights = data.advanced_insights || {};
    const basicStats = insights.basic_stats || {};
    
    document.getElementById('executiveSummary').innerHTML = `
        <h3>📊 Advanced Analytics Summary</h3>
        <div class="summary-box">
            <h4>Analysis Results</h4>
            <p>Processed ${data.total_processed || 0} feedback entries</p>
            <p>Average Confidence: ${((basicStats.avg_confidence || 0) * 100).toFixed(1)}%</p>
            <p>Analysis Status: ${data.success ? 'Completed Successfully' : 'Completed with Warnings'}</p>
        </div>
    `;
    
    // Display sentiment distribution if available
    if (basicStats.sentiment_distribution) {
        let distributionHTML = '<h3>📊 Sentiment Distribution</h3><div class="metric-grid">';
        Object.entries(basicStats.sentiment_distribution).forEach(([sentiment, count]) => {
            distributionHTML += `
                <div class="metric-box">
                    <h4>${count}</h4>
                    <p>${sentiment} Feedback</p>
                </div>
            `;
        });
        distributionHTML += '</div>';
        document.getElementById('keyMetrics').innerHTML = distributionHTML;
    }
    
    // Display clustering results if available
    if (data.clusters && typeof data.clusters === 'object' && !data.clusters.error) {
        let clustersHTML = '<h3>🔍 Feedback Clusters</h3>';
        Object.entries(data.clusters).forEach(([clusterName, cluster]) => {
            if (cluster.size && cluster.top_terms) {
                clustersHTML += `
                    <div class="item-box">
                        <h4>${clusterName.replace('_', ' ').toUpperCase()} (${cluster.size} items)</h4>
                        <p><strong>Key Terms:</strong> ${cluster.top_terms.slice(0, 5).join(', ')}</p>
                        <p><strong>Example:</strong> "${cluster.examples && cluster.examples[0] ? cluster.examples[0].substring(0, 100) + '...' : 'N/A'}"</p>
                    </div>
                `;
            }
        });
        document.getElementById('strengthsSection').innerHTML = clustersHTML;
    } else {
        document.getElementById('strengthsSection').innerHTML = `
            <h3>🔍 Clustering Analysis</h3>
            <div class="item-box">
                <p>Clustering analysis was not available for this dataset.</p>
            </div>
        `;
    }
    
    // Show basic process methodology
    displayProcessDetails();
}

function resetAnalysis() {
    document.getElementById('progressSection').style.display = 'none';
    document.getElementById('resultsSection').style.display = 'none';
    document.getElementById('fileInput').value = '';
    document.getElementById('fileInfo').innerHTML = '';
    uploadedFiles = [];
}


function downloadPDFReport() {
    const printWindow = window.open('', '_blank', 'width=1200,height=800');
    
    // Get current data
    const stats = window.currentStats || {};
    const insights = window.currentInsights || {};
    
    printWindow.document.write(`
        <!DOCTYPE html>
        <html>
        <head>
            <title>Student Sentiment Analysis Report</title>
            <meta charset="UTF-8">
            <style>
                * { margin: 0; padding: 0; box-sizing: border-box; }
                body {
                    font-family: 'Arial', 'Helvetica', sans-serif;
                    line-height: 1.6;
                    color: #333;
                    background: white;
                }
                .report-container {
                    max-width: 210mm;
                    margin: 0 auto;
                    padding: 20mm;
                    background: white;
                }
                .report-cover {
                    text-align: center;
                    padding: 60px 40px;
                    border: 3px solid #667eea;
                    margin-bottom: 40px;
                    page-break-after: always;
                }
                .report-cover h1 {
                    font-size: 2.5rem;
                    color: #667eea;
                    margin-bottom: 20px;
                    font-weight: bold;
                }
                .report-cover .subtitle {
                    font-size: 1.3rem;
                    color: #555;
                    margin-bottom: 40px;
                }
                .report-cover .meta {
                    margin-top: 40px;
                    padding-top: 20px;
                    border-top: 2px solid #ecf0f1;
                }
                .report-cover .meta p {
                    margin: 10px 0;
                    color: #777;
                    font-size: 1.1rem;
                }
                h2 {
                    color: #2c3e50;
                    font-size: 1.8rem;
                    margin: 30px 0 15px 0;
                    padding-bottom: 10px;
                    border-bottom: 3px solid #667eea;
                }
                h3 {
                    color: #34495e;
                    font-size: 1.3rem;
                    margin: 20px 0 10px 0;
                }
                .summary-box {
                    background: linear-gradient(135deg, #667eea, #764ba2);
                    color: white;
                    padding: 25px;
                    border-radius: 10px;
                    margin: 20px 0;
                }
                .summary-box h4 {
                    font-size: 1.5rem;
                    margin-bottom: 15px;
                }
                .summary-box p {
                    margin: 10px 0;
                    line-height: 1.8;
                }
                .stats-table {
                    width: 100%;
                    border-collapse: collapse;
                    margin: 20px 0;
                }
                .stats-table th, .stats-table td {
                    padding: 12px;
                    text-align: left;
                    border-bottom: 1px solid #ddd;
                }
                .stats-table th {
                    background: #667eea;
                    color: white;
                    font-weight: bold;
                }
                .stats-table tr:nth-child(even) {
                    background: #f8f9fa;
                }
                .item-box {
                    background: #f8f9fa;
                    padding: 15px;
                    margin: 10px 0;
                    border-left: 4px solid #667eea;
                    border-radius: 5px;
                    page-break-inside: avoid;
                }
                .item-box h4 {
                    color: #2c3e50;
                    margin-bottom: 8px;
                }
                .item-box p {
                    color: #555;
                    margin: 5px 0;
                }
                .badge {
                    display: inline-block;
                    padding: 4px 12px;
                    border-radius: 12px;
                    font-size: 0.85rem;
                    font-weight: bold;
                    margin-left: 10px;
                }
                .badge-high { background: #e74c3c; color: white; }
                .badge-medium { background: #f39c12; color: white; }
                .badge-low { background: #95a5a6; color: white; }
                .conclusion {
                    background: #ecf0f1;
                    padding: 25px;
                    border-radius: 10px;
                    margin: 30px 0;
                }
                .footer {
                    text-align: center;
                    margin-top: 40px;
                    padding-top: 20px;
                    border-top: 2px solid #ecf0f1;
                    color: #95a5a6;
                    font-size: 0.9rem;
                }
                @media print {
                    body { margin: 0; }
                    .report-container { padding: 15mm; }
                    @page { margin: 15mm; }
                }
            </style>
        </head>
        <body>
            <div class="report-container">
                <div class="report-cover">
                    <h1>📊 Student Sentiment Analysis Report</h1>
                    <p class="subtitle">Comprehensive Feedback Analysis & Teaching Strategy Recommendations</p>
                    <div class="meta">
                        <p><strong>Report Date:</strong> ${new Date().toLocaleDateString('en-US', { year: 'numeric', month: 'long', day: 'numeric' })}</p>
                        <p><strong>Generated By:</strong> Advanced NLP Sentiment Analysis System</p>
                        <p><strong>Analysis Method:</strong> Ensemble Model (TextBlob + VADER)</p>
                    </div>
                </div>
                
                ${document.getElementById('executiveSummary').innerHTML}
                
                <h2>📊 Statistical Overview</h2>
                <table class="stats-table">
                    <tr>
                        <th>Metric</th>
                        <th>Value</th>
                        <th>Percentage</th>
                    </tr>
                    <tr>
                        <td><strong>Total Feedback</strong></td>
                        <td>${document.getElementById('totalCount').textContent}</td>
                        <td>100%</td>
                    </tr>
                    <tr>
                        <td>✅ Positive Responses</td>
                        <td>${document.getElementById('positiveCount').textContent}</td>
                        <td>${document.getElementById('positivePercent').textContent}</td>
                    </tr>
                    <tr>
                        <td>❌ Negative Responses</td>
                        <td>${document.getElementById('negativeCount').textContent}</td>
                        <td>${document.getElementById('negativePercent').textContent}</td>
                    </tr>
                    <tr>
                        <td>➖ Neutral Responses</td>
                        <td>${document.getElementById('neutralCount').textContent}</td>
                        <td>${document.getElementById('neutralPercent').textContent}</td>
                    </tr>
                </table>
                
                ${document.getElementById('strengthsSection').innerHTML}
                ${document.getElementById('concernsSection').innerHTML}
                ${document.getElementById('teachingStrategies').innerHTML}
                ${document.getElementById('recommendationsSection').innerHTML}
                ${document.getElementById('actionItemsSection').innerHTML}
                ${document.getElementById('conclusionSection').innerHTML}
                
                <div class="footer">
                    <p>This report was generated using advanced Natural Language Processing techniques</p>
                    <p>© ${new Date().getFullYear()} Advanced Student Sentiment Analysis System</p>
                </div>
            </div>
            <script>
                window.onload = function() {
                    setTimeout(function() {
                        window.print();
                    }, 500);
                };
            </script>
        </body>
        </html>
    `);
    
    printWindow.document.close();
}

function printReport() {
    window.print();
}

function showTab(tabName) {
    // Hide all tab contents
    document.querySelectorAll('.tab-content').forEach(tab => {
        tab.classList.remove('active');
    });
    
    // Remove active class from all buttons
    document.querySelectorAll('.tab-btn').forEach(btn => {
        btn.classList.remove('active');
    });
    
    // Show selected tab
    document.getElementById(tabName + '-tab').classList.add('active');
    
    // Add active class to clicked button
    event.target.classList.add('active');
}

function displayProcessDetails() {
    const container = document.getElementById('processDetails');
    
    let html = `
    <h2 style="color: #38bdf8; margin-bottom: 25px; font-size: 1.8rem;">🔍 Complete NLP Analysis Process</h2>
    <p style="color: #cbd5e1; margin-bottom: 30px; line-height: 1.6;">This section explains the comprehensive 7-step process used to analyze all student feedback using advanced Natural Language Processing techniques.</p>
    
    <!-- Step 1: Text Preprocessing -->
    <div class="process-step">
        <h4>🔧 Step 1: Text Preprocessing Pipeline</h4>
        <div class="step-detail">
            <strong>Purpose:</strong> Clean and standardize all feedback text for accurate analysis<br><br>
            <strong>Sub-steps:</strong><br>
            • <strong>Lowercase Conversion:</strong> Convert all text to lowercase for consistency<br>
            • <strong>Text Cleaning:</strong> Remove special characters, extra spaces, and normalize punctuation<br>
            • <strong>Tokenization:</strong> Split text into individual words (tokens)<br>
            • <strong>Stopword Removal:</strong> Remove common words (the, and, is, etc.) that don't carry sentiment<br>
            • <strong>Lemmatization:</strong> Convert words to their base form based on available POS information<br><br>
            <div class="calculation">
                <strong>Example Transformation:</strong><br>
                Original: "The professor's teaching is REALLY amazing!!!"<br>
                → Lowercase: "the professor's teaching is really amazing!!!"<br>
                → Cleaned: "the professor teaching is really amazing"<br>
                → Tokenized: ["the", "professor", "teaching", "is", "really", "amazing"]<br>
                → Stopwords Removed: ["professor", "teaching", "really", "amazing"]<br>
                → Lemmatized: ["professor", "teach", "really", "amaze"]
            </div>
        </div>
    </div>
    
    <!-- Step 2: TextBlob Analysis -->
    <div class="process-step">
        <h4>📊 Step 2: TextBlob Sentiment Analysis</h4>
        <div class="step-detail">
            <strong>Method:</strong> TextBlob estimates sentiment using a predefined lexicon and basic linguistic rules rather than deep contextual understanding<br>
            <strong>Algorithm:</strong> Uses pre-trained models with word polarity scores and simple grammatical patterns<br><br>
            <strong>Output Metrics:</strong><br>
            • <strong>Polarity Score:</strong> Range from -1.0 (most negative) to +1.0 (most positive)<br>
            • <strong>Subjectivity Score:</strong> Range from 0.0 (objective) to 1.0 (subjective)<br><br>
            <div class="calculation">
                <strong>Classification Formula:</strong><br>
                if polarity > 0.1: sentiment = "Positive"<br>
                elif polarity < -0.1: sentiment = "Negative"<br>
                else: sentiment = "Neutral"<br><br>
                <strong>How it works:</strong><br>
                • Applies predefined word polarity scores from lexicon<br>
                • Uses basic linguistic rules for modifiers<br>
                • Calculates weighted average based on word importance<br>
                • Limited contextual analysis compared to deep learning models
            </div>
        </div>
    </div>
    
    <!-- Step 3: VADER Analysis -->
    <div class="process-step">
        <h4>🎯 Step 3: VADER Sentiment Analysis</h4>
        <div class="step-detail">
            <strong>Method:</strong> Lexicon and rule-based sentiment analysis optimized for social media text<br>
            <strong>Algorithm:</strong> Uses pre-built sentiment lexicon with 7,500+ words and emoticons<br><br>
            <strong>Output Metrics:</strong><br>
            • <strong>Positive Score:</strong> Proportion of positive sentiment (0.0 to 1.0)<br>
            • <strong>Negative Score:</strong> Proportion of negative sentiment (0.0 to 1.0)<br>
            • <strong>Neutral Score:</strong> Proportion of neutral sentiment (0.0 to 1.0)<br>
            • <strong>Compound Score:</strong> Overall sentiment (-1.0 to +1.0)<br><br>
            <div class="calculation">
                <strong>Compound Score Formula:</strong><br>
                compound = normalize(sum_of_valence_scores)<br>
                where normalize() maps scores to [-1, +1] range<br><br>
                <strong>Classification Rules:</strong><br>
                if compound >= 0.05: sentiment = "Positive"<br>
                elif compound <= -0.05: sentiment = "Negative"<br>
                else: sentiment = "Neutral"<br><br>
                <strong>Special Features:</strong><br>
                • Handles capitalization (AMAZING vs amazing)<br>
                • Recognizes punctuation emphasis (!!!, ???)<br>
                • Processes emoticons and emojis<br>
                • Accounts for degree modifiers (very, extremely)
            </div>
        </div>
    </div>
    
    <!-- Step 4: Ensemble Calculation -->
    <div class="process-step">
        <h4>⚖️ Step 4: Custom Ensemble Model Calculation</h4>
        <div class="step-detail">
            <strong>Purpose:</strong> A custom heuristic-based ensemble strategy was designed to combine TextBlob and VADER outputs<br>
            <strong>Method:</strong> Weighted average based on text length characteristics<br><br>
            <div class="calculation">
                <strong>Weight Assignment Formula:</strong><br>
                text_length = number_of_words_in_feedback<br>
                if text_length < 10:<br>
                &nbsp;&nbsp;&nbsp;&nbsp;vader_weight = 0.6  # VADER better for short text<br>
                &nbsp;&nbsp;&nbsp;&nbsp;textblob_weight = 0.4<br>
                else:<br>
                &nbsp;&nbsp;&nbsp;&nbsp;vader_weight = 0.5  # Equal weights for longer text<br>
                &nbsp;&nbsp;&nbsp;&nbsp;textblob_weight = 0.5<br><br>
                <strong>Ensemble Score Calculation:</strong><br>
                ensemble_score = (textblob_polarity × textblob_weight) + (vader_compound × vader_weight)<br><br>
                <strong>Example:</strong><br>
                TextBlob Score: 0.8, VADER Score: 0.6, Text Length: 5 words<br>
                ensemble_score = (0.8 × 0.4) + (0.6 × 0.6) = 0.32 + 0.36 = 0.68<br><br>
                <strong>Note:</strong> This is a custom heuristic approach, not a standard published ensemble method.
            </div>
        </div>
    </div>
    
    <!-- Step 5: Linguistic Rules -->
    <div class="process-step">
        <h4>📝 Step 5: Heuristic Linguistic Rules Application</h4>
        <div class="step-detail">
            <strong>Purpose:</strong> Apply custom NLP rules to refine sentiment accuracy<br>
            <strong>Rules Applied:</strong><br><br>
            <strong>1. Negation Handling:</strong><br>
            • <strong>Detection:</strong> Words like "not", "never", "hardly", "barely"<br>
            • <strong>Effect:</strong> Flips sentiment and reduces intensity by 50%<br>
            • <strong>Formula:</strong> modified_score = original_score × (-0.5)<br><br>
            <strong>2. Intensifier Detection:</strong><br>
            • <strong>Words:</strong> "very", "extremely", "absolutely", "completely", "really"<br>
            • <strong>Effect:</strong> Amplifies sentiment strength<br>
            • <strong>Formula:</strong> modified_score = original_score × (1 + 0.2 × intensifier_count)<br><br>
            <strong>3. Diminisher Detection:</strong><br>
            • <strong>Words:</strong> "slightly", "somewhat", "fairly", "rather", "quite"<br>
            • <strong>Effect:</strong> Reduces sentiment intensity<br>
            • <strong>Formula:</strong> modified_score = original_score × (1 - 0.15 × diminisher_count)<br><br>
            <strong>4. Punctuation Analysis:</strong><br>
            • <strong>Exclamation Marks:</strong> Boost sentiment by 10% per mark (max 30%)<br>
            • <strong>Question Marks:</strong> Reduce confidence by 10% (uncertainty indicator)<br><br>
            <div class="calculation">
                <strong>Combined Rules Formula:</strong><br>
                final_score = clamp(apply_all_rules(ensemble_score), -1.0, 1.0)<br><br>
                <strong>Important Note:</strong> The rule weights were empirically chosen based on heuristic experimentation and are not derived from a trained statistical model.<br><br>
                <strong>Example Application:</strong><br>
                Text: "This is not very good!!!"<br>
                1. Ensemble Score: 0.4<br>
                2. Negation Applied: 0.4 × (-0.5) = -0.2<br>
                3. Intensifier "very": -0.2 × (1 + 0.2) = -0.24<br>
                4. Exclamation Boost: -0.24 × (1 + 0.3) = -0.312<br>
                5. Final Score: -0.312 (Negative sentiment)
            </div>
        </div>
    </div>
    
    <!-- Step 6: Emotion Detection -->
    <div class="process-step">
        <h4>😊 Step 6: Rule-Based Emotion Detection System</h4>
        <div class="step-detail">
            <strong>Method:</strong> Keyword-based emotion classification with negation handling<br>
            <strong>Emotions Detected:</strong> Joy, Anger, Sadness, Fear, Surprise<br><br>
            <strong>Emotion Keywords Database:</strong><br>
            • <strong>Joy:</strong> happy, great, excellent, amazing, wonderful, fantastic, love, enjoy, pleased, delighted<br>
            • <strong>Anger:</strong> angry, hate, terrible, awful, worst, horrible, disgusting, furious, annoyed<br>
            • <strong>Sadness:</strong> sad, disappointed, unhappy, depressed, miserable, upset, discouraged<br>
            • <strong>Fear:</strong> afraid, scared, worried, anxious, nervous, concerned, frightened<br>
            • <strong>Surprise:</strong> surprised, shocked, unexpected, amazing, wow, astonished<br><br>
            <div class="calculation">
                <strong>Emotion Scoring Algorithm:</strong><br>
                for each emotion_category:<br>
                &nbsp;&nbsp;&nbsp;&nbsp;emotion_score = 0<br>
                &nbsp;&nbsp;&nbsp;&nbsp;for each keyword in emotion_keywords:<br>
                &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;if keyword found in text:<br>
                &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;if negation_before_keyword:<br>
                &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;emotion_score -= 0.5<br>
                &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;else:<br>
                &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;emotion_score += 1<br>
                &nbsp;&nbsp;&nbsp;&nbsp;emotion_scores[emotion] = max(0, emotion_score)<br><br>
                <strong>Dominant Emotion:</strong> emotion with highest score > 0<br>
                <strong>Example:</strong> "I'm really happy and excited!" → Joy: 2, Surprise: 1 → Dominant: Joy<br><br>
                <strong>Limitation:</strong> This emotion detection module is rule-based and provides indicative emotional trends rather than precise psychological emotion classification.
            </div>
        </div>
    </div>
    
    <!-- Step 7: Final Classification -->
    <div class="process-step" style="border-left-color: #22c55e;">
        <h4>🎯 Step 7: Final Sentiment Classification & Strength Scoring</h4>
        <div class="step-detail">
            <strong>Classification Logic:</strong> Convert numerical scores to categorical labels<br>
            <strong>Strength Calculation:</strong> Measure sentiment intensity (not statistical confidence)<br><br>
            <div class="calculation">
                <strong>Final Classification Rules:</strong><br>
                if final_score > 0.1:<br>
                &nbsp;&nbsp;&nbsp;&nbsp;sentiment = "Positive"<br>
                elif final_score < -0.1:<br>
                &nbsp;&nbsp;&nbsp;&nbsp;sentiment = "Negative"<br>
                else:<br>
                &nbsp;&nbsp;&nbsp;&nbsp;sentiment = "Neutral"<br><br>
                <strong>Sentiment Strength Calculation:</strong><br>
                strength_score = abs(final_score)  # Absolute value of score<br>
                strength_percentage = strength_score × 100<br><br>
                <strong>Important Note:</strong> The absolute sentiment score is used as a proxy for sentiment intensity, not statistical confidence.<br><br>
                <strong>Sentiment Strength Classification:</strong><br>
                if abs(final_score) > 0.7: strength = "Very Strong"<br>
                elif abs(final_score) > 0.5: strength = "Strong"<br>
                elif abs(final_score) > 0.3: strength = "Moderate"<br>
                elif abs(final_score) > 0.1: strength = "Weak"<br>
                else: strength = "Neutral"<br><br>
                <strong>Complete Example:</strong><br>
                Text: "The professor is absolutely amazing!"<br>
                → Final Score: 0.85<br>
                → Sentiment: Positive<br>
                → Strength Score: 85%<br>
                → Strength Level: Very Strong<br>
                → Dominant Emotion: Joy
            </div>
        </div>
    </div>
    
    <!-- Summary -->
    <div class="process-step" style="border-left-color: #f59e0b; background: rgba(245, 158, 11, 0.1);">
        <h4>📋 Process Summary & Technical Specifications</h4>
        <div class="step-detail">
            <strong>Total Feedback Analyzed:</strong> ${window.currentStats ? window.currentStats.total_feedback : 'N/A'}<br>
            <strong>Processing Time:</strong> ~0.1-0.3 seconds per feedback<br>
            <strong>Models Used:</strong> TextBlob + VADER Custom Ensemble<br>
            <strong>Expected Accuracy:</strong> Based on reported performance of TextBlob and VADER in prior studies<br>
            <strong>Languages Supported:</strong> English (primary), with basic support for other Latin-script languages<br><br>
            <strong>Key Technical Characteristics:</strong><br>
            • <strong>Ensemble Method:</strong> Custom heuristic combination of lexicon-based approaches<br>
            • <strong>Rule-Based Processing:</strong> Handles negation, intensifiers, and linguistic patterns<br>
            • <strong>Emotion Detection:</strong> Keyword-based indicative emotional trend analysis<br>
            • <strong>Strength Scoring:</strong> Sentiment intensity measurement (not probabilistic confidence)<br>
            • <strong>Scalability:</strong> Processes large datasets efficiently with linear time complexity<br>
            • <strong>Interpretability:</strong> Clear step-by-step rule-based analysis process<br><br>
            <strong>Academic Disclaimer:</strong> This system uses heuristic approaches and rule-based methods. Results should be interpreted as indicative trends rather than precise psychological or statistical measurements.
        </div>
    </div>
    `;
    
    container.innerHTML = html;
}
