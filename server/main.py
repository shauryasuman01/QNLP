from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import pandas as pd
import io
# Placeholder imports for our future modules
# from qnlp_model import analyze_sentiment

app = FastAPI(title="QNLP Student Feedback Analyser")

# CORS for frontend connection
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify the frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"message": "QNLP Backend is Active"}

@app.post("/analyze")
async def analyze_feedback(file: UploadFile = File(...)):
    if not file.filename.endswith('.csv'):
        raise HTTPException(status_code=400, detail="Invalid file format. Please upload a CSV.")
    
    try:
        contents = await file.read()
        df = pd.read_csv(io.StringIO(contents.decode('utf-8')))
        
        # Helper to find columns loosely
        def find_cols(keywords):
            for col in df.columns:
                if any(k.lower() in col.lower() for k in keywords):
                    return col
            return None

        # Check for the complex form columns first
        # We will concatenate: Understanding + Teaching + Labs + Suggestions
        col_understanding = find_cols(["Understanding", "Concepts"])
        col_teaching = find_cols(["Teaching", "Methodology"])
        col_labs = find_cols(["Labs", "Practical"])
        col_suggestions = find_cols(["Suggestions", "Improve"])
        
        target_texts = []
        is_complex = False

        if col_suggestions and (col_understanding or col_teaching):
            is_complex = True
            # Create a composite text for analysis
            for index, row in df.iterrows():
                # Combine relevant fields
                parts = []
                if col_understanding: parts.append(str(row[col_understanding]))
                if col_teaching: parts.append(str(row[col_teaching]))
                if col_labs: parts.append(str(row[col_labs]))
                if col_suggestions: parts.append(str(row[col_suggestions]))
                target_texts.append(" | ".join(parts))
        else:
            # Fallback to single column search
            possible_cols = ["Feedback", "feedback", "Review", "review", "Comments", "comments", "Text", "text"]
            target_col = None
            for col in possible_cols:
                if col in df.columns:
                    target_col = col
                    break
            
            if not target_col:
                # Last resort: use the last column
                target_col = df.columns[-1]
            
            target_texts = df[target_col].astype(str).tolist()

        # Use the actual QNLP model
        from qnlp_model import model
        
        # Analyze the texts
        analysis_results = model.predict(target_texts)
        
        # Combine original data with results
        combined_results = []
        for i, (text, res) in enumerate(zip(target_texts, analysis_results)):
            # For display, if it's really long (complex mode), maybe just show the first part or suggestions
            display_text = text
            if is_complex and len(text) > 100:
                 display_text = text[:100] + "..."

            combined_results.append({
                "text": display_text, 
                "full_text": text, # Keep full text if needed
                "sentiment": res["sentiment"],
                "score": res["score"],
                "quantum_val": res["quantum_expectation"]
            })
            
        return {
            "status": "success", 
            "filename": file.filename, 
            "total_records": len(df),
            "data": combined_results 
        }
        
    except Exception as e:
        return {"error": str(e)}
