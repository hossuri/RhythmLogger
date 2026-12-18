export type ResultOCRRequest = {//OCR用ひな形
  imageFiles: File[]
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
  //は飛んでくるやつ横流し+ID系くらいになります
  userId: Number;
  gameId: Number;
  OCRResponse: ResultOCRResponse;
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