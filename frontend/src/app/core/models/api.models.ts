export type UserRole = 'ADMIN' | 'COACH' | 'MEMBER';
export type PlanCode = 'BASIC' | 'PREMIUM' | 'KING';
export type SubscriptionStatus = 'PENDING' | 'ACTIVE' | 'CANCELLED' | 'EXPIRED';
export type PaymentStatus = 'SUCCESS' | 'DECLINED' | 'PENDING';

export interface User {
  id: number;
  username: string;
  email: string;
  first_name: string;
  last_name: string;
  role: UserRole;
  is_active: boolean;
  phone: string | null;
  birth_date: string | null;
  height_cm: number | null;
  fitness_goal: string | null;
  avatar_url: string | null;
  xp: number;
  level: number;
  created_at: string;
}

export interface AuthResponse {
  access_token: string;
  token_type: string;
  user: User;
}

export interface Plan {
  id: number;
  code: PlanCode;
  name: string;
  price_cents: number;
  description: string;
  features: string[];
  max_bookings_per_week: number;
  has_coaching: boolean;
  has_online_classes: boolean;
  color: string;
}

export interface Subscription {
  id: number;
  plan: Plan;
  status: SubscriptionStatus;
  start_date: string;
  end_date: string;
  auto_renew: boolean;
  created_at: string;
}

export interface Payment {
  id: number;
  subscription_id: number;
  amount_cents: number;
  currency: string;
  status: PaymentStatus;
  reference: string;
  card_last4: string;
  message: string;
  created_at: string;
}

export interface SubscriptionResult {
  subscription: Subscription | null;
  payment: Payment;
  success: boolean;
}

export type ProgramLevel = 'BEGINNER' | 'INTERMEDIATE' | 'ADVANCED';
export type SessionType =
  | 'STRENGTH'
  | 'CARDIO'
  | 'YOGA'
  | 'PILATES'
  | 'GYMNASTICS'
  | 'BODYWEIGHT'
  | 'BIKE';

export interface Exercise {
  id: number;
  name: string;
  description: string;
  sets: number;
  reps: string;
  duration_sec: number | null;
  rest_sec: number;
  position: number;
}

export interface Program {
  id: number;
  title: string;
  slug: string;
  description: string;
  level: ProgramLevel;
  session_type: SessionType;
  duration_min: number;
  objective: string;
  progression: string;
  video_url: string | null;
  images: string[];
  exercises: Exercise[];
}

export type ClassType =
  | 'HIIT'
  | 'YOGA'
  | 'PILATES'
  | 'CARDIO'
  | 'STRENGTH'
  | 'ABS_GLUTES'
  | 'ZUMBA'
  | 'CROSSFIT';

export interface LiveClass {
  id: number;
  title: string;
  class_type: ClassType;
  coach_id: number | null;
  gym_id: number | null;
  is_online: boolean;
  start_at: string;
  duration_min: number;
  capacity: number;
  room: string;
  description: string;
  stream_url: string | null;
  coach_name: string | null;
  gym_name: string | null;
  booked_count: number;
  spots_left: number;
  is_booked: boolean;
  booking_id?: number;
}

export interface Booking {
  id: number;
  live_class_id: number;
  status: 'CONFIRMED' | 'CANCELLED' | 'ATTENDED';
  created_at: string;
  cancelled_at: string | null;
  live_class: LiveClass | null;
}

export interface Gym {
  id: number;
  name: string;
  slug: string;
  description: string;
  address: string;
  city: string;
  postal_code: string;
  latitude: number;
  longitude: number;
  opening_hours: Record<string, string>;
  equipment: string[];
  capacity: number;
  image_url: string;
  phone: string;
}

export interface GymDetail {
  gym: Gym;
  upcoming_classes: {
    id: number;
    title: string;
    class_type: ClassType;
    start_at: string;
    duration_min: number;
    coach_name: string | null;
  }[];
  coaches: { id: number; name: string }[];
}

export type Difficulty = 'EASY' | 'MEDIUM' | 'HARD';
export type ParticipationStatus = 'IN_PROGRESS' | 'COMPLETED';

export interface Challenge {
  id: number;
  title: string;
  description: string;
  exercise_description: string;
  target_value: number;
  unit: string;
  xp_reward: number;
  badge: string;
  difficulty: Difficulty;
  challenge_date: string;
  mascot_hint: string;
  participation_status: ParticipationStatus | null;
  progress_value: number;
}

export interface Participation {
  id: number;
  challenge_id: number;
  status: ParticipationStatus;
  progress_value: number;
  xp_awarded: number;
  completed_at: string | null;
  challenge: Challenge;
}

export interface LeaderboardEntry {
  rank: number;
  username: string;
  full_name: string;
  xp: number;
  level: number;
  badges: number;
}

export interface Measurement {
  id: number;
  weight_kg: number;
  height_cm: number;
  bmi: number;
  body_fat_pct: number | null;
  notes: string;
  measured_at: string;
}

export interface HealthStats {
  bmi: number | null;
  bmi_label: string;
  weight_kg: number | null;
  height_cm: number | null;
  weight_change_30d: number | null;
  daily_calories_estimate: number | null;
  daily_burn_estimate: number | null;
  measurement_count: number;
  disclaimer: string;
}

export interface Goal {
  id: number;
  title: string;
  target_value: number;
  current_value: number;
  unit: string;
  deadline: string | null;
  status: 'ACTIVE' | 'ACHIEVED' | 'ABANDONED';
  created_at: string;
}

export interface NutritionTip {
  id: number;
  title: string;
  content: string;
  category: string;
  icon: string;
  tip_date: string;
}

export interface Recipe {
  id: number;
  title: string;
  description: string;
  meal_type: string;
  calories: number;
  protein_g: number;
  carbs_g: number;
  fat_g: number;
  prep_min: number;
  ingredients: string[];
  steps: string[];
  image_url: string;
}

export interface Contact {
  id: number;
  username: string;
  full_name: string;
  role: UserRole;
  avatar_url: string | null;
  level: number;
  is_online: boolean;
  unread_count: number;
  last_message: string | null;
  last_message_at: string | null;
  last_message_from_me: boolean;
}

export interface ChatMessage {
  id: number;
  sender_id: number;
  recipient_id: number;
  body: string;
  created_at: string;
  read_at: string | null;
  sender_name: string;
  sender_username: string;
  sender_role: UserRole | null;
  recipient_name: string;
}

export interface ReadReceipt {
  updated: number;
  read_at: string;
  reader_id: number;
  peer_id: number;
}

export interface DashboardSummary {
  user_xp: number;
  user_level: number;
  active_subscription: {
    id: number;
    plan: PlanCode;
    name: string;
    end_date: string;
    status: string;
  } | null;
  next_booking: {
    id: number;
    title: string;
    start_at: string;
    coach_name: string | null;
    is_online: boolean;
    gym_name: string | null;
  } | null;
  bookings_count: number;
  today_challenge: {
    id: number;
    title: string;
    target_value: number;
    unit: string;
    xp_reward: number;
    status: string | null;
    progress_value: number;
  } | null;
  last_measurement: { weight_kg: number; bmi: number; measured_at: string } | null;
  recommendations: string[];
}
