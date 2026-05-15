"""
Bob REST API Server
Enables external integrations (VS Code, CI/CD, etc.)
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Dict, Optional
import uvicorn
from pathlib import Path

app = FastAPI(
    title="Bob API",
    description="REST API for Bob - Your AI Development Companion",
    version="1.0.0"
)

# Enable CORS for browser-based integrations
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Request/Response Models
class AnalyzeRequest(BaseModel):
    code: str
    file: str
    language: Optional[str] = "python"

class Pattern(BaseModel):
    id: str
    type: str
    message: str
    confidence: float
    line: int
    suggestion: str

class AnalyzeResponse(BaseModel):
    patterns: List[Pattern]
    avg_confidence: float
    issues_count: int

class LearnRequest(BaseModel):
    pattern_type: str
    code_before: str
    code_after: str
    description: str

class InsightsResponse(BaseModel):
    total_patterns: int
    total_errors: int
    avg_confidence: float
    top_patterns: List[Dict]

# Mock Bob Brain (replace with actual implementation)
class MockBobBrain:
    def analyze(self, code: str, file: str) -> List[Pattern]:
        """Analyze code and detect patterns"""
        patterns = []
        
        # Example pattern detection
        if "time.sleep" in code:
            patterns.append(Pattern(
                id="016",
                type="unnecessary_sleep",
                message="Unnecessary time.sleep() detected",
                confidence=94.0,
                line=code.split('\n').index([l for l in code.split('\n') if 'time.sleep' in l][0]) + 1 if any('time.sleep' in l for l in code.split('\n')) else 1,
                suggestion="Remove or reduce sleep duration"
            ))
        
        if "for" in code and "for" in code and "append" in code:
            patterns.append(Pattern(
                id="017",
                type="nested_loop_append",
                message="Nested loop with append detected",
                confidence=96.5,
                line=1,
                suggestion="Use list comprehension or generator"
            ))
        
        return patterns
    
    def learn_pattern(self, pattern_type: str, code_before: str, code_after: str, description: str):
        """Learn a new pattern"""
        # In real implementation, save to database
        return True
    
    def get_insights(self) -> InsightsResponse:
        """Get current insights"""
        return InsightsResponse(
            total_patterns=18,
            total_errors=32844,
            avg_confidence=95.3,
            top_patterns=[
                {"id": "001", "type": "missing_import", "count": 18116},
                {"id": "016", "type": "unnecessary_sleep", "count": 1},
                {"id": "017", "type": "nested_loop_append", "count": 1}
            ]
        )

brain = MockBobBrain()

# API Endpoints

@app.get("/")
async def root():
    """API root - health check"""
    return {
        "status": "online",
        "message": "Bob API is running",
        "version": "1.0.0",
        "endpoints": {
            "analyze": "/analyze",
            "learn": "/learn",
            "insights": "/insights",
            "health": "/health"
        }
    }

@app.get("/health")
async def health():
    """Health check endpoint"""
    return {"status": "healthy", "bob": "ready"}

@app.post("/analyze", response_model=AnalyzeResponse)
async def analyze_code(request: AnalyzeRequest):
    """
    Analyze code and return detected patterns
    
    Example:
    ```
    POST /analyze
    {
        "code": "def foo():\\n    time.sleep(5)",
        "file": "test.py",
        "language": "python"
    }
    ```
    """
    try:
        patterns = brain.analyze(request.code, request.file)
        
        avg_confidence = sum(p.confidence for p in patterns) / len(patterns) if patterns else 0.0
        
        return AnalyzeResponse(
            patterns=patterns,
            avg_confidence=avg_confidence,
            issues_count=len(patterns)
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Analysis failed: {str(e)}")

@app.post("/learn")
async def learn_pattern(request: LearnRequest):
    """
    Teach Bob a new pattern
    
    Example:
    ```
    POST /learn
    {
        "pattern_type": "custom_optimization",
        "code_before": "slow code",
        "code_after": "fast code",
        "description": "Optimized by using generator"
    }
    ```
    """
    try:
        success = brain.learn_pattern(
            request.pattern_type,
            request.code_before,
            request.code_after,
            request.description
        )
        
        if success:
            return {
                "status": "learned",
                "message": f"Pattern '{request.pattern_type}' learned successfully"
            }
        else:
            raise HTTPException(status_code=400, detail="Failed to learn pattern")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Learning failed: {str(e)}")

@app.get("/insights", response_model=InsightsResponse)
async def get_insights():
    """
    Get Bob's current insights and statistics
    
    Returns information about learned patterns, error tracking, and confidence scores
    """
    try:
        return brain.get_insights()
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to get insights: {str(e)}")

@app.get("/patterns")
async def list_patterns():
    """List all learned patterns"""
    return {
        "patterns": [
            {"id": "001", "type": "missing_import", "confidence": 99.9},
            {"id": "016", "type": "unnecessary_sleep", "confidence": 94.0},
            {"id": "017", "type": "nested_loop_append", "confidence": 96.5},
            {"id": "018", "type": "quadratic_complexity", "confidence": 93.2}
        ]
    }

@app.get("/stats")
async def get_stats():
    """Get Bob's statistics"""
    return {
        "total_patterns": 18,
        "total_errors_tracked": 32844,
        "avg_confidence": 95.3,
        "files_analyzed": 1247,
        "learning_sessions": 201
    }

def start_server(host: str = "0.0.0.0", port: int = 8765):
    """Start the Bob API server"""
    print(f"🤖 Bob API starting on http://{host}:{port}")
    print(f"📚 API docs available at http://{host}:{port}/docs")
    uvicorn.run(app, host=host, port=port)

if __name__ == "__main__":
    start_server()
