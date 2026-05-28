from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text as text_sql, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class CarCatalog(Base):
    __tablename__ = "car_catalog"

    id = Column(Integer, primary_key=True, autoincrement=True)
    model_name = Column(String)
    brand_inspiration = Column(String)
    base_speed = Column(Integer)
    base_handling = Column(Integer)
    base_drift_rating = Column(Integer)
    nitro_capacity = Column(Integer)
    engine_sound_profile = Column(String)
    unlock_cost = Column(Integer)
    is_unlocked_by_default = Column(Integer)
    rarity_tier = Column(String)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class CarCustomizations(Base):
    __tablename__ = "car_customizations"

    id = Column(Integer, primary_key=True, autoincrement=True)
    car_id = Column(Integer)
    paint_finish = Column(String)
    paint_color_hex = Column(String, nullable=True)
    body_kit_id = Column(Integer, nullable=True)
    spoiler_id = Column(Integer, nullable=True)
    rim_id = Column(Integer, nullable=True)
    window_tint = Column(String, nullable=True)
    underglow_color = Column(String, nullable=True)
    decal_id = Column(Integer, nullable=True)
    turbo_tier = Column(Integer)
    nitro_tier = Column(Integer)
    suspension_tier = Column(Integer)
    tire_tier = Column(Integer)
    current_damage_level = Column(Integer)
    neon_underglow_active = Column(Integer)
    updated_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class Cars(Base):
    __tablename__ = "cars"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer)
    model_name = Column(String)
    brand_inspiration = Column(String)
    performance_tier = Column(Integer)
    paint_color = Column(String)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class Characters(Base):
    __tablename__ = "characters"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String)
    lore_description = Column(String, nullable=True)
    passive_ability = Column(String)
    passive_ability_value = Column(Float, nullable=True)
    visual_aura_color = Column(String, nullable=True)
    badge_icon_url = Column(String, nullable=True)
    unlock_condition = Column(String, nullable=True)
    rarity_tier = Column(String)
    hud_accent_color = Column(String, nullable=True)
    aura_color = Column(String, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class CosmeticItems(Base):
    __tablename__ = "cosmetic_items"

    id = Column(Integer, primary_key=True, autoincrement=True)
    item_type = Column(String)
    item_name = Column(String)
    unlock_cost = Column(Integer)
    rarity_tier = Column(String)
    preview_image_url = Column(String, nullable=True)
    is_active = Column(Integer)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class DriftChallengeScores(Base):
    __tablename__ = "drift_challenge_scores"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer)
    map_id = Column(Integer)
    car_id = Column(Integer)
    character_id = Column(Integer, nullable=True)
    score = Column(Integer)
    max_angle_degrees = Column(Float, nullable=True)
    longest_chain = Column(Integer)
    session_duration_ms = Column(Integer, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class FuelTransactions(Base):
    __tablename__ = "fuel_transactions"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer)
    car_id = Column(Integer)
    transaction_type = Column(String)
    fuel_amount = Column(Float)
    repair_shop_id = Column(Integer, nullable=True)
    currency_spent = Column(Integer)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class Leaderboard(Base):
    __tablename__ = "leaderboard"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer)
    total_wins = Column(Integer)
    best_lap_ms = Column(Integer, nullable=True)
    rank_points = Column(Integer)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class LeaderboardEntries(Base):
    __tablename__ = "leaderboard_entries"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer)
    map_id = Column(Integer)
    race_mode_id = Column(Integer)
    season_id = Column(Integer, nullable=True)
    scope = Column(String)
    best_lap_time_ms = Column(Integer, nullable=True)
    best_drift_score = Column(Integer)
    total_wins = Column(Integer)
    total_races = Column(Integer)
    police_escape_streak = Column(Integer)
    rank_points = Column(Integer)
    rank_position = Column(Integer, nullable=True)
    updated_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class LobbyParticipants(Base):
    __tablename__ = "lobby_participants"

    id = Column(Integer, primary_key=True, autoincrement=True)
    lobby_id = Column(Integer)
    user_id = Column(Integer)
    car_id = Column(Integer)
    character_id = Column(Integer, nullable=True)
    is_ready = Column(Integer)
    joined_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class Maps(Base):
    __tablename__ = "maps"

    id = Column(Integer, primary_key=True, autoincrement=True)
    map_key = Column(String)
    display_name = Column(String)
    biome_type = Column(String)
    weather_pattern = Column(String, nullable=True)
    difficulty_rating = Column(Integer)
    traffic_density = Column(String)
    is_active = Column(Integer)
    preview_video_url = Column(String, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class MultiplayerLobbies(Base):
    __tablename__ = "multiplayer_lobbies"

    id = Column(Integer, primary_key=True, autoincrement=True)
    host_user_id = Column(Integer)
    map_id = Column(Integer)
    race_mode_id = Column(Integer)
    lobby_status = Column(String)
    max_players = Column(Integer)
    current_players = Column(Integer)
    is_private = Column(Integer)
    invite_code = Column(String, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    updated_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class PlayerAchievements(Base):
    __tablename__ = "player_achievements"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer)
    achievement_key = Column(String)
    achievement_name = Column(String)
    description = Column(String, nullable=True)
    xp_reward = Column(Integer)
    currency_reward = Column(Integer)
    unlocked_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class PlayerCharacters(Base):
    __tablename__ = "player_characters"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer)
    character_id = Column(Integer)
    unlocked_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    is_active = Column(Integer)


class PlayerFriends(Base):
    __tablename__ = "player_friends"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer)
    friend_user_id = Column(Integer)
    status = Column(String)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    updated_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class PlayerInventory(Base):
    __tablename__ = "player_inventory"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer)
    cosmetic_item_id = Column(Integer)
    acquired_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class PlayerMissionProgress(Base):
    __tablename__ = "player_mission_progress"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer)
    mission_id = Column(Integer)
    status = Column(String)
    completed_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    attempts = Column(Integer)
    best_time_ms = Column(Integer, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class PlayerProfiles(Base):
    __tablename__ = "player_profiles"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer)
    username = Column(String)
    rank_tier = Column(String)
    rank_points = Column(Integer)
    total_xp = Column(Integer)
    currency_balance = Column(Integer)
    selected_character_id = Column(Integer, nullable=True)
    selected_car_id = Column(Integer, nullable=True)
    is_guest = Column(Integer)
    total_wins = Column(Integer)
    total_races = Column(Integer)
    police_escape_streak = Column(Integer)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    updated_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class PlayerSeasonRewards(Base):
    __tablename__ = "player_season_rewards"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer)
    season_id = Column(Integer)
    rank_tier_achieved = Column(String)
    reward_claimed = Column(Integer)
    claimed_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class PoliceChaseRecords(Base):
    __tablename__ = "police_chase_records"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer)
    map_id = Column(Integer)
    character_id = Column(Integer, nullable=True)
    car_id = Column(Integer)
    max_stars_reached = Column(Integer)
    escaped = Column(Integer)
    duration_ms = Column(Integer, nullable=True)
    cops_evaded = Column(Integer)
    roadblocks_passed = Column(Integer)
    xp_earned = Column(Integer)
    currency_earned = Column(Integer)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class RaceModes(Base):
    __tablename__ = "race_modes"

    id = Column(Integer, primary_key=True, autoincrement=True)
    mode_key = Column(String)
    display_name = Column(String)
    description = Column(String, nullable=True)
    entry_fee = Column(Integer)
    xp_multiplier = Column(Float)
    currency_multiplier = Column(Float)
    min_players = Column(Integer)
    max_players = Column(Integer)
    is_active = Column(Integer)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class RaceResults(Base):
    __tablename__ = "race_results"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer)
    character_id = Column(Integer, nullable=True)
    map_name = Column(String)
    finish_position = Column(Integer, nullable=True)
    lap_time_ms = Column(Integer, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class RaceSessionResults(Base):
    __tablename__ = "race_session_results"

    id = Column(Integer, primary_key=True, autoincrement=True)
    session_id = Column(Integer)
    user_id = Column(Integer)
    car_id = Column(Integer)
    character_id = Column(Integer, nullable=True)
    finish_position = Column(Integer, nullable=True)
    lap_time_ms = Column(Integer, nullable=True)
    total_race_time_ms = Column(Integer, nullable=True)
    drift_score = Column(Integer)
    police_escaped = Column(Integer)
    police_stars_reached = Column(Integer)
    nitro_used_count = Column(Integer)
    xp_earned = Column(Integer)
    currency_earned = Column(Integer)
    dnf = Column(Integer)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class RaceSessions(Base):
    __tablename__ = "race_sessions"

    id = Column(Integer, primary_key=True, autoincrement=True)
    map_id = Column(Integer)
    race_mode_id = Column(Integer)
    session_status = Column(String)
    weather_override = Column(String, nullable=True)
    total_laps = Column(Integer)
    is_multiplayer = Column(Integer)
    started_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    ended_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class RankSeasonRewards(Base):
    __tablename__ = "rank_season_rewards"

    id = Column(Integer, primary_key=True, autoincrement=True)
    season_id = Column(Integer)
    rank_tier = Column(String)
    reward_type = Column(String)
    reward_value = Column(Integer)
    reward_description = Column(String, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class RankSeasons(Base):
    __tablename__ = "rank_seasons"

    id = Column(Integer, primary_key=True, autoincrement=True)
    season_name = Column(String)
    season_number = Column(Integer)
    starts_at_dt = Column(DateTime, server_default=text_sql("now()"))
    ends_at_dt = Column(DateTime, server_default=text_sql("now()"))
    is_active = Column(Integer)
    reward_description = Column(String, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class RepairShops(Base):
    __tablename__ = "repair_shops"

    id = Column(Integer, primary_key=True, autoincrement=True)
    shop_name = Column(String)
    map_id = Column(Integer)
    repair_cost_per_unit = Column(Integer)
    fuel_cost_per_unit = Column(Integer)
    world_x_position = Column(Float, nullable=True)
    world_y_position = Column(Float, nullable=True)
    world_z_position = Column(Float, nullable=True)
    is_active = Column(Integer)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class StoryMissions(Base):
    __tablename__ = "story_missions"

    id = Column(Integer, primary_key=True, autoincrement=True)
    mission_title = Column(String)
    mission_description = Column(String, nullable=True)
    map_id = Column(Integer)
    sequence_order = Column(Integer)
    xp_reward = Column(Integer)
    currency_reward = Column(Integer)
    unlock_condition = Column(String, nullable=True)
    cutscene_url = Column(String, nullable=True)
    is_active = Column(Integer)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class Users(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, autoincrement=True)
    email = Column(String)
    password = Column(String)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


