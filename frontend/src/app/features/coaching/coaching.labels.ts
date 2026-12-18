import { ProgramLevel, SessionType } from '../../core/models/api.models';

export const LEVEL_LABELS: Record<ProgramLevel, string> = {
  BEGINNER: 'Débutant',
  INTERMEDIATE: 'Intermédiaire',
  ADVANCED: 'Avancé',
};

export const LEVEL_CLASSES: Record<ProgramLevel, string> = {
  BEGINNER: 'badge--green',
  INTERMEDIATE: 'badge--orange',
  ADVANCED: 'badge--red',
};

export const SESSION_LABELS: Record<SessionType, string> = {
  STRENGTH: 'Musculation',
  CARDIO: 'Cardio',
  YOGA: 'Yoga',
  PILATES: 'Pilates',
  GYMNASTICS: 'Gymnastique',
  BODYWEIGHT: 'Sans matériel',
  BIKE: 'Bike',
};

export const SESSION_ICONS: Record<SessionType, string> = {
  STRENGTH: 'fitness_center',
  CARDIO: 'directions_run',
  YOGA: 'self_improvement',
  PILATES: 'accessibility_new',
  GYMNASTICS: 'sports_gymnastics',
  BODYWEIGHT: 'sports_martial_arts',
  BIKE: 'directions_bike',
};
