export interface MatchingResult {
  technical_score: number;
  experience_score: number;
  education_score: number;
  project_score: number;
  soft_skill_score: number;
  language_score: number;

  overall_score: number;
  confidence_score: number;

  matched_skills: string[];
  missing_skills: string[];

  strengths: string[];
  weaknesses: string[];

  recommendation: string;
  summary: string;

  interview_questions: string[];
}

export interface AnalyzeResponse {
  report: MatchingResult;
  analysis_mode?: "cloud" | "offline";
  duration_ms?: number;
}