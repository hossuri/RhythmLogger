export type ResultOCRRequest = {//OCR用ひな形
  images: string[]
}

export type ResultOCRResponse = {//OCRからの返り値想定 別でエラーはいたフラグとかも作ろうかな
  songTitle: string;
  difficulty: string;

  judgementJson: Record<string, Number>;
  APScore: Number;
  APRate: Number;
  FCScore: Number;
  FCRate: Number;
  lamp?: string;
}

export type ResultRegisterRequest = {//データベースに投げるひな形
  userId: Number;
  gameId: Number;
  songTitle: string;
  difficulty: string;
  playMode?: string;
  judgementJson: Record<string, Number>;
  rawScore: number;
  rate: number;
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