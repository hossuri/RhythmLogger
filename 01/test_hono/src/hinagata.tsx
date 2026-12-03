export type ResultOCRRequest = {//OCR用ひな形
  gameId: number;
  userId: number;
  imageFiles: File[]
}

export type ResultRegisterRequest = {//OCRからの返り値想定
  gameId: Number;
  userId: number;
  songTitle: string;
  difficulty: string;

  playMode?: string;
  judgementJson: Record<string, number>;
  rawScore: number;
  rate: number;
  rank?: string;
  lamp: string;
  playedAt: string;
}

export type ResultSearchRequest = {//フロントから飛んでくる検索用ひな形
  gameTitle: string;
  songTitle?: string[];
  difficulty?: string[];

  minLevel?: number;
  maxLevel?: number;

  playMode?: string[];
  lamp?: string[];

  minRate?: number;
  maxRate?: number;
  
  playedAfter?: string;
  playedBefore?: string;
}