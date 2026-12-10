export type ResultOCRRequest = {//OCR用ひな形
  gameId: number;
  userId: number;
  imageFiles: File[]
}

export type ResultOCRResponse = {//OCRからの返り値想定 別でエラーはいたフラグとかも作ろうかな
  gameId: Number;
  userId: number;
  songTitle: string;
  difficulty: string;

  playMode?: string;
  judgementJson: Record<string, number>;
  rawScore: number;
  rate: number;
  rank?: string;
  lamp?: string;
  playedAt: string;
}

export type ResultRegisterRequest = {//データベースに投げるひな形
  userId: Number;
  gameId: Number;
  songTitle: string;
  difficulty: string;
  playMode?: string;
  judgementJson: Record<string, number>;
  rawScore: number;
  rate: number;
  rank?: string;
  lamp?: string;
  playedAt: string;
}

export type ResultSearchRequest = {//フロントから飛んでくる検索用ひな形
  gameId: Number;
  userId: Number;
  songTitle?: string[];
  difficulty?: string[];

  minLevel?: string;
  maxLevel?: string;

  playMode?: string[];
  lamp?: string[];

  minRate?: number;
  maxRate?: number;
  
  playedAfter?: string;
  playedBefore?: string;
}