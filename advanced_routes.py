@app.route('/advanced_analysis/<filename>')
def advanced_analysis(filename):
    filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    
    if not os.path.exists(filepath):
        return jsonify({'error': 'File not found'}), 404
    
    try:
        df = pd.read_csv(filepath)
        
        # Auto-detect feedback column
        feedback_col = None
        possible_names = ['feedback', 'comment', 'review', 'text', 'response', 'opinion', 'remarks']
        
        for col in df.columns:
            if col.lower() in possible_names:
                feedback_col = col
                break
        
        if feedback_col is None:
            for col in df.columns:
                if df[col].dtype == 'object' and df[col].str.len().mean() > 10:
                    feedback_col = col
                    break
        
        if feedback_col is None:
            return jsonify({'error': 'No suitable feedback column found'}), 400
        
        # Extract texts
        texts = [str(row[feedback_col]) for _, row in df.iterrows() 
                if str(row[feedback_col]).strip() and str(row[feedback_col]).lower() != 'nan']
        
        if len(texts) < 10:
            return jsonify({'error': 'Need at least 10 valid feedback entries for advanced analysis'}), 400
        
        # Perform scalable analysis
        results = scalable_analyzer.batch_analyze(texts, batch_size=100)
        results_df = pd.DataFrame(results)
        
        # Advanced analytics
        advanced_insights = advanced_analytics.comprehensive_analysis(results_df)
        
        # Clustering analysis
        clusters = scalable_analyzer.cluster_feedback(texts, n_clusters=min(5, len(texts)//10))
        
        # Generate advanced visualizations
        advanced_charts = advanced_analytics.generate_advanced_visualizations(results_df, advanced_insights)
        
        # Extract advanced features
        advanced_features = scalable_analyzer.extract_advanced_features(texts)
        
        return jsonify({
            'success': True,
            'total_processed': len(results),
            'advanced_insights': advanced_insights,
            'clusters': clusters,
            'advanced_charts': advanced_charts,
            'feature_summary': {
                'tfidf_features': advanced_features['tfidf'].shape[1] if 'tfidf' in advanced_features else 0,
                'topics': advanced_features['topics'].shape[1] if 'topics' in advanced_features else 0,
                'text_stats': advanced_features['text_stats'].describe().to_dict() if 'text_stats' in advanced_features else {}
            }
        })
    
    except Exception as e:
        print(f"Advanced analysis error for {filename}: {str(e)}")
        import traceback
        traceback.print_exc()
        return jsonify({'error': f'Advanced analysis error: {str(e)}'}), 500

@app.route('/export_analysis/<filename>')
def export_analysis(filename):
    """Export comprehensive analysis report"""
    try:
        # Get analysis results
        analysis_response = advanced_analysis(filename)
        
        if analysis_response.status_code != 200:
            return analysis_response
        
        analysis_data = analysis_response.get_json()
        
        # Export to file
        export_path = f'reports/advanced_analysis_{filename.replace(".csv", "")}.json'
        advanced_analytics.export_analysis_report(analysis_data, export_path)
        
        return send_file(export_path, as_attachment=True)
    
    except Exception as e:
        return jsonify({'error': f'Export error: {str(e)}'}), 500