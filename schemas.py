from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class CarCatalog(BaseModel):
    model_name: str
    brand_inspiration: str
    base_speed: int
    base_handling: int
    base_drift_rating: int
    nitro_capacity: int
    engine_sound_profile: str
    unlock_cost: int
    is_unlocked_by_default: int
    rarity_tier: str
    created_at_dt: Optional[Any]=None


class ReadCarCatalog(BaseModel):
    model_name: str
    brand_inspiration: str
    base_speed: int
    base_handling: int
    base_drift_rating: int
    nitro_capacity: int
    engine_sound_profile: str
    unlock_cost: int
    is_unlocked_by_default: int
    rarity_tier: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class CarCustomizations(BaseModel):
    car_id: int
    paint_finish: str
    paint_color_hex: Optional[str]=None
    body_kit_id: Optional[Union[int, float]]=None
    spoiler_id: Optional[Union[int, float]]=None
    rim_id: Optional[Union[int, float]]=None
    window_tint: Optional[str]=None
    underglow_color: Optional[str]=None
    decal_id: Optional[Union[int, float]]=None
    turbo_tier: int
    nitro_tier: int
    suspension_tier: int
    tire_tier: int
    current_damage_level: int
    neon_underglow_active: int
    updated_at_dt: Optional[Any]=None


class ReadCarCustomizations(BaseModel):
    car_id: int
    paint_finish: str
    paint_color_hex: Optional[str]=None
    body_kit_id: Optional[Union[int, float]]=None
    spoiler_id: Optional[Union[int, float]]=None
    rim_id: Optional[Union[int, float]]=None
    window_tint: Optional[str]=None
    underglow_color: Optional[str]=None
    decal_id: Optional[Union[int, float]]=None
    turbo_tier: int
    nitro_tier: int
    suspension_tier: int
    tire_tier: int
    current_damage_level: int
    neon_underglow_active: int
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Cars(BaseModel):
    user_id: int
    model_name: str
    brand_inspiration: str
    performance_tier: int
    paint_color: str
    created_at_dt: Optional[Any]=None


class ReadCars(BaseModel):
    user_id: int
    model_name: str
    brand_inspiration: str
    performance_tier: int
    paint_color: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Characters(BaseModel):
    name: str
    lore_description: Optional[str]=None
    passive_ability: str
    passive_ability_value: Optional[float]=None
    visual_aura_color: Optional[str]=None
    badge_icon_url: Optional[str]=None
    unlock_condition: Optional[str]=None
    rarity_tier: str
    hud_accent_color: Optional[str]=None
    aura_color: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadCharacters(BaseModel):
    name: str
    lore_description: Optional[str]=None
    passive_ability: str
    passive_ability_value: Optional[float]=None
    visual_aura_color: Optional[str]=None
    badge_icon_url: Optional[str]=None
    unlock_condition: Optional[str]=None
    rarity_tier: str
    hud_accent_color: Optional[str]=None
    aura_color: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class CosmeticItems(BaseModel):
    item_type: str
    item_name: str
    unlock_cost: int
    rarity_tier: str
    preview_image_url: Optional[str]=None
    is_active: int
    created_at_dt: Optional[Any]=None


class ReadCosmeticItems(BaseModel):
    item_type: str
    item_name: str
    unlock_cost: int
    rarity_tier: str
    preview_image_url: Optional[str]=None
    is_active: int
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class DriftChallengeScores(BaseModel):
    user_id: int
    map_id: int
    car_id: int
    character_id: Optional[Union[int, float]]=None
    score: int
    max_angle_degrees: Optional[float]=None
    longest_chain: int
    session_duration_ms: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadDriftChallengeScores(BaseModel):
    user_id: int
    map_id: int
    car_id: int
    character_id: Optional[Union[int, float]]=None
    score: int
    max_angle_degrees: Optional[float]=None
    longest_chain: int
    session_duration_ms: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class FuelTransactions(BaseModel):
    user_id: int
    car_id: int
    transaction_type: str
    fuel_amount: float
    repair_shop_id: Optional[Union[int, float]]=None
    currency_spent: int
    created_at_dt: Optional[Any]=None


class ReadFuelTransactions(BaseModel):
    user_id: int
    car_id: int
    transaction_type: str
    fuel_amount: float
    repair_shop_id: Optional[Union[int, float]]=None
    currency_spent: int
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Leaderboard(BaseModel):
    user_id: int
    total_wins: int
    best_lap_ms: Optional[Union[int, float]]=None
    rank_points: int
    created_at_dt: Optional[Any]=None


class ReadLeaderboard(BaseModel):
    user_id: int
    total_wins: int
    best_lap_ms: Optional[Union[int, float]]=None
    rank_points: int
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class LeaderboardEntries(BaseModel):
    user_id: int
    map_id: int
    race_mode_id: int
    season_id: Optional[Union[int, float]]=None
    scope: str
    best_lap_time_ms: Optional[Union[int, float]]=None
    best_drift_score: int
    total_wins: int
    total_races: int
    police_escape_streak: int
    rank_points: int
    rank_position: Optional[Union[int, float]]=None
    updated_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None


class ReadLeaderboardEntries(BaseModel):
    user_id: int
    map_id: int
    race_mode_id: int
    season_id: Optional[Union[int, float]]=None
    scope: str
    best_lap_time_ms: Optional[Union[int, float]]=None
    best_drift_score: int
    total_wins: int
    total_races: int
    police_escape_streak: int
    rank_points: int
    rank_position: Optional[Union[int, float]]=None
    updated_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class LobbyParticipants(BaseModel):
    lobby_id: int
    user_id: int
    car_id: int
    character_id: Optional[Union[int, float]]=None
    is_ready: int
    joined_at_dt: Optional[Any]=None


class ReadLobbyParticipants(BaseModel):
    lobby_id: int
    user_id: int
    car_id: int
    character_id: Optional[Union[int, float]]=None
    is_ready: int
    joined_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Maps(BaseModel):
    map_key: str
    display_name: str
    biome_type: str
    weather_pattern: Optional[str]=None
    difficulty_rating: int
    traffic_density: str
    is_active: int
    preview_video_url: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadMaps(BaseModel):
    map_key: str
    display_name: str
    biome_type: str
    weather_pattern: Optional[str]=None
    difficulty_rating: int
    traffic_density: str
    is_active: int
    preview_video_url: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class MultiplayerLobbies(BaseModel):
    host_user_id: int
    map_id: int
    race_mode_id: int
    lobby_status: str
    max_players: int
    current_players: int
    is_private: int
    invite_code: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadMultiplayerLobbies(BaseModel):
    host_user_id: int
    map_id: int
    race_mode_id: int
    lobby_status: str
    max_players: int
    current_players: int
    is_private: int
    invite_code: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class PlayerAchievements(BaseModel):
    user_id: int
    achievement_key: str
    achievement_name: str
    description: Optional[str]=None
    xp_reward: int
    currency_reward: int
    unlocked_at_dt: Optional[Any]=None


class ReadPlayerAchievements(BaseModel):
    user_id: int
    achievement_key: str
    achievement_name: str
    description: Optional[str]=None
    xp_reward: int
    currency_reward: int
    unlocked_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class PlayerCharacters(BaseModel):
    user_id: int
    character_id: int
    unlocked_at_dt: Optional[Any]=None
    is_active: int


class ReadPlayerCharacters(BaseModel):
    user_id: int
    character_id: int
    unlocked_at_dt: Optional[Any]=None
    is_active: int
    class Config:
        from_attributes = True


class PlayerFriends(BaseModel):
    user_id: int
    friend_user_id: int
    status: str
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadPlayerFriends(BaseModel):
    user_id: int
    friend_user_id: int
    status: str
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class PlayerInventory(BaseModel):
    user_id: int
    cosmetic_item_id: int
    acquired_at_dt: Optional[Any]=None


class ReadPlayerInventory(BaseModel):
    user_id: int
    cosmetic_item_id: int
    acquired_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class PlayerMissionProgress(BaseModel):
    user_id: int
    mission_id: int
    status: str
    completed_at_dt: Optional[Any]=None
    attempts: int
    best_time_ms: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadPlayerMissionProgress(BaseModel):
    user_id: int
    mission_id: int
    status: str
    completed_at_dt: Optional[Any]=None
    attempts: int
    best_time_ms: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class PlayerProfiles(BaseModel):
    user_id: int
    username: str
    rank_tier: str
    rank_points: int
    total_xp: int
    currency_balance: int
    selected_character_id: Optional[Union[int, float]]=None
    selected_car_id: Optional[Union[int, float]]=None
    is_guest: int
    total_wins: int
    total_races: int
    police_escape_streak: int
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadPlayerProfiles(BaseModel):
    user_id: int
    username: str
    rank_tier: str
    rank_points: int
    total_xp: int
    currency_balance: int
    selected_character_id: Optional[Union[int, float]]=None
    selected_car_id: Optional[Union[int, float]]=None
    is_guest: int
    total_wins: int
    total_races: int
    police_escape_streak: int
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class PlayerSeasonRewards(BaseModel):
    user_id: int
    season_id: int
    rank_tier_achieved: str
    reward_claimed: int
    claimed_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None


class ReadPlayerSeasonRewards(BaseModel):
    user_id: int
    season_id: int
    rank_tier_achieved: str
    reward_claimed: int
    claimed_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class PoliceChaseRecords(BaseModel):
    user_id: int
    map_id: int
    character_id: Optional[Union[int, float]]=None
    car_id: int
    max_stars_reached: int
    escaped: int
    duration_ms: Optional[Union[int, float]]=None
    cops_evaded: int
    roadblocks_passed: int
    xp_earned: int
    currency_earned: int
    created_at_dt: Optional[Any]=None


class ReadPoliceChaseRecords(BaseModel):
    user_id: int
    map_id: int
    character_id: Optional[Union[int, float]]=None
    car_id: int
    max_stars_reached: int
    escaped: int
    duration_ms: Optional[Union[int, float]]=None
    cops_evaded: int
    roadblocks_passed: int
    xp_earned: int
    currency_earned: int
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class RaceModes(BaseModel):
    mode_key: str
    display_name: str
    description: Optional[str]=None
    entry_fee: int
    xp_multiplier: float
    currency_multiplier: float
    min_players: int
    max_players: int
    is_active: int
    created_at_dt: Optional[Any]=None


class ReadRaceModes(BaseModel):
    mode_key: str
    display_name: str
    description: Optional[str]=None
    entry_fee: int
    xp_multiplier: float
    currency_multiplier: float
    min_players: int
    max_players: int
    is_active: int
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class RaceResults(BaseModel):
    user_id: int
    character_id: Optional[Union[int, float]]=None
    map_name: str
    finish_position: Optional[Union[int, float]]=None
    lap_time_ms: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadRaceResults(BaseModel):
    user_id: int
    character_id: Optional[Union[int, float]]=None
    map_name: str
    finish_position: Optional[Union[int, float]]=None
    lap_time_ms: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class RaceSessionResults(BaseModel):
    session_id: int
    user_id: int
    car_id: int
    character_id: Optional[Union[int, float]]=None
    finish_position: Optional[Union[int, float]]=None
    lap_time_ms: Optional[Union[int, float]]=None
    total_race_time_ms: Optional[Union[int, float]]=None
    drift_score: int
    police_escaped: int
    police_stars_reached: int
    nitro_used_count: int
    xp_earned: int
    currency_earned: int
    dnf: int
    created_at_dt: Optional[Any]=None


class ReadRaceSessionResults(BaseModel):
    session_id: int
    user_id: int
    car_id: int
    character_id: Optional[Union[int, float]]=None
    finish_position: Optional[Union[int, float]]=None
    lap_time_ms: Optional[Union[int, float]]=None
    total_race_time_ms: Optional[Union[int, float]]=None
    drift_score: int
    police_escaped: int
    police_stars_reached: int
    nitro_used_count: int
    xp_earned: int
    currency_earned: int
    dnf: int
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class RaceSessions(BaseModel):
    map_id: int
    race_mode_id: int
    session_status: str
    weather_override: Optional[str]=None
    total_laps: int
    is_multiplayer: int
    started_at_dt: Optional[Any]=None
    ended_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None


class ReadRaceSessions(BaseModel):
    map_id: int
    race_mode_id: int
    session_status: str
    weather_override: Optional[str]=None
    total_laps: int
    is_multiplayer: int
    started_at_dt: Optional[Any]=None
    ended_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class RankSeasonRewards(BaseModel):
    season_id: int
    rank_tier: str
    reward_type: str
    reward_value: int
    reward_description: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadRankSeasonRewards(BaseModel):
    season_id: int
    rank_tier: str
    reward_type: str
    reward_value: int
    reward_description: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class RankSeasons(BaseModel):
    season_name: str
    season_number: int
    starts_at_dt: Any
    ends_at_dt: Any
    is_active: int
    reward_description: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadRankSeasons(BaseModel):
    season_name: str
    season_number: int
    starts_at_dt: Any
    ends_at_dt: Any
    is_active: int
    reward_description: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class RepairShops(BaseModel):
    shop_name: str
    map_id: int
    repair_cost_per_unit: int
    fuel_cost_per_unit: int
    world_x_position: Optional[float]=None
    world_y_position: Optional[float]=None
    world_z_position: Optional[float]=None
    is_active: int
    created_at_dt: Optional[Any]=None


class ReadRepairShops(BaseModel):
    shop_name: str
    map_id: int
    repair_cost_per_unit: int
    fuel_cost_per_unit: int
    world_x_position: Optional[float]=None
    world_y_position: Optional[float]=None
    world_z_position: Optional[float]=None
    is_active: int
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class StoryMissions(BaseModel):
    mission_title: str
    mission_description: Optional[str]=None
    map_id: int
    sequence_order: int
    xp_reward: int
    currency_reward: int
    unlock_condition: Optional[str]=None
    cutscene_url: Optional[str]=None
    is_active: int
    created_at_dt: Optional[Any]=None


class ReadStoryMissions(BaseModel):
    mission_title: str
    mission_description: Optional[str]=None
    map_id: int
    sequence_order: int
    xp_reward: int
    currency_reward: int
    unlock_condition: Optional[str]=None
    cutscene_url: Optional[str]=None
    is_active: int
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostCars(BaseModel):
    user_id: Union[int, float] = Field(...)
    model_name: str = Field(..., max_length=100)
    brand_inspiration: str = Field(..., max_length=50)
    performance_tier: Union[int, float] = Field(...)
    paint_color: str = Field(..., max_length=30)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostCarCatalog(BaseModel):
    model_name: str = Field(..., max_length=100)
    brand_inspiration: str = Field(..., max_length=50)
    base_speed: Union[int, float] = Field(...)
    base_handling: Union[int, float] = Field(...)
    base_drift_rating: Union[int, float] = Field(...)
    nitro_capacity: Union[int, float] = Field(...)
    engine_sound_profile: str = Field(..., max_length=50)
    unlock_cost: Union[int, float] = Field(...)
    is_unlocked_by_default: Union[int, float] = Field(...)
    rarity_tier: str = Field(..., max_length=20)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutCarCatalogId(BaseModel):
    id: str = Field(..., max_length=100)
    model_name: str = Field(..., max_length=100)
    brand_inspiration: str = Field(..., max_length=50)
    base_speed: Union[int, float] = Field(...)
    base_handling: Union[int, float] = Field(...)
    base_drift_rating: Union[int, float] = Field(...)
    nitro_capacity: Union[int, float] = Field(...)
    engine_sound_profile: str = Field(..., max_length=50)
    unlock_cost: Union[int, float] = Field(...)
    is_unlocked_by_default: Union[int, float] = Field(...)
    rarity_tier: str = Field(..., max_length=20)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostCharacters(BaseModel):
    name: str = Field(..., max_length=50)
    lore_description: Optional[str]=None
    passive_ability: str = Field(..., max_length=100)
    passive_ability_value: Optional[Any]=None
    visual_aura_color: Optional[str]=None
    badge_icon_url: Optional[str]=None
    unlock_condition: Optional[str]=None
    rarity_tier: str = Field(..., max_length=20)
    hud_accent_color: Optional[str]=None
    aura_color: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutCharactersId(BaseModel):
    id: str = Field(..., max_length=100)
    name: str = Field(..., max_length=50)
    lore_description: Optional[str]=None
    passive_ability: str = Field(..., max_length=100)
    passive_ability_value: Optional[Any]=None
    visual_aura_color: Optional[str]=None
    badge_icon_url: Optional[str]=None
    unlock_condition: Optional[str]=None
    rarity_tier: str = Field(..., max_length=20)
    hud_accent_color: Optional[str]=None
    aura_color: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostFuelTransactions(BaseModel):
    user_id: Union[int, float] = Field(...)
    car_id: Union[int, float] = Field(...)
    transaction_type: str = Field(..., max_length=20)
    fuel_amount: Any = Field(...)
    repair_shop_id: Optional[Union[int, float]]=None
    currency_spent: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutFuelTransactionsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    car_id: Union[int, float] = Field(...)
    transaction_type: str = Field(..., max_length=20)
    fuel_amount: Any = Field(...)
    repair_shop_id: Optional[Union[int, float]]=None
    currency_spent: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlayerProfiles(BaseModel):
    user_id: Union[int, float] = Field(...)
    username: str = Field(..., max_length=50)
    rank_tier: str = Field(..., max_length=30)
    rank_points: Union[int, float] = Field(...)
    total_xp: Union[int, float] = Field(...)
    currency_balance: Union[int, float] = Field(...)
    selected_character_id: Optional[Union[int, float]]=None
    selected_car_id: Optional[Union[int, float]]=None
    is_guest: Union[int, float] = Field(...)
    total_wins: Union[int, float] = Field(...)
    total_races: Union[int, float] = Field(...)
    police_escape_streak: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutPlayerProfilesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    username: str = Field(..., max_length=50)
    rank_tier: str = Field(..., max_length=30)
    rank_points: Union[int, float] = Field(...)
    total_xp: Union[int, float] = Field(...)
    currency_balance: Union[int, float] = Field(...)
    selected_character_id: Optional[Union[int, float]]=None
    selected_car_id: Optional[Union[int, float]]=None
    is_guest: Union[int, float] = Field(...)
    total_wins: Union[int, float] = Field(...)
    total_races: Union[int, float] = Field(...)
    police_escape_streak: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlayerCharacters(BaseModel):
    user_id: Union[int, float] = Field(...)
    character_id: Union[int, float] = Field(...)
    unlocked_at_dt: Optional[str]=None
    is_active: Union[int, float] = Field(...)

    class Config:
        from_attributes = True



class PutPlayerCharactersId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    character_id: Union[int, float] = Field(...)
    unlocked_at_dt: Optional[str]=None
    is_active: Union[int, float] = Field(...)

    class Config:
        from_attributes = True



class PostPlayerFriends(BaseModel):
    user_id: Union[int, float] = Field(...)
    friend_user_id: Union[int, float] = Field(...)
    status: str = Field(..., max_length=20)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutPlayerFriendsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    friend_user_id: Union[int, float] = Field(...)
    status: str = Field(..., max_length=20)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutCarsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    model_name: str = Field(..., max_length=100)
    brand_inspiration: str = Field(..., max_length=50)
    performance_tier: Union[int, float] = Field(...)
    paint_color: str = Field(..., max_length=30)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlayerMissionProgress(BaseModel):
    user_id: Union[int, float] = Field(...)
    mission_id: Union[int, float] = Field(...)
    status: str = Field(..., max_length=20)
    completed_at_dt: Optional[str]=None
    attempts: Union[int, float] = Field(...)
    best_time_ms: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutPlayerMissionProgressId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    mission_id: Union[int, float] = Field(...)
    status: str = Field(..., max_length=20)
    completed_at_dt: Optional[str]=None
    attempts: Union[int, float] = Field(...)
    best_time_ms: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlayerAchievements(BaseModel):
    user_id: Union[int, float] = Field(...)
    achievement_key: str = Field(..., max_length=100)
    achievement_name: str = Field(..., max_length=150)
    description: Optional[str]=None
    xp_reward: Union[int, float] = Field(...)
    currency_reward: Union[int, float] = Field(...)
    unlocked_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutPlayerAchievementsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    achievement_key: str = Field(..., max_length=100)
    achievement_name: str = Field(..., max_length=150)
    description: Optional[str]=None
    xp_reward: Union[int, float] = Field(...)
    currency_reward: Union[int, float] = Field(...)
    unlocked_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostLeaderboardEntries(BaseModel):
    user_id: Union[int, float] = Field(...)
    map_id: Union[int, float] = Field(...)
    race_mode_id: Union[int, float] = Field(...)
    season_id: Optional[Union[int, float]]=None
    scope: str = Field(..., max_length=20)
    best_lap_time_ms: Optional[Union[int, float]]=None
    best_drift_score: Union[int, float] = Field(...)
    total_wins: Union[int, float] = Field(...)
    total_races: Union[int, float] = Field(...)
    police_escape_streak: Union[int, float] = Field(...)
    rank_points: Union[int, float] = Field(...)
    rank_position: Optional[Union[int, float]]=None
    updated_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutLeaderboardEntriesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    map_id: Union[int, float] = Field(...)
    race_mode_id: Union[int, float] = Field(...)
    season_id: Optional[Union[int, float]]=None
    scope: str = Field(..., max_length=20)
    best_lap_time_ms: Optional[Union[int, float]]=None
    best_drift_score: Union[int, float] = Field(...)
    total_wins: Union[int, float] = Field(...)
    total_races: Union[int, float] = Field(...)
    police_escape_streak: Union[int, float] = Field(...)
    rank_points: Union[int, float] = Field(...)
    rank_position: Optional[Union[int, float]]=None
    updated_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlayerSeasonRewards(BaseModel):
    user_id: Union[int, float] = Field(...)
    season_id: Union[int, float] = Field(...)
    rank_tier_achieved: str = Field(..., max_length=30)
    reward_claimed: Union[int, float] = Field(...)
    claimed_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutPlayerSeasonRewardsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    season_id: Union[int, float] = Field(...)
    rank_tier_achieved: str = Field(..., max_length=30)
    reward_claimed: Union[int, float] = Field(...)
    claimed_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostMaps(BaseModel):
    map_key: str = Field(..., max_length=50)
    display_name: str = Field(..., max_length=100)
    biome_type: str = Field(..., max_length=50)
    weather_pattern: Optional[str]=None
    difficulty_rating: Union[int, float] = Field(...)
    traffic_density: str = Field(..., max_length=20)
    is_active: Union[int, float] = Field(...)
    preview_video_url: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutMapsId(BaseModel):
    id: str = Field(..., max_length=100)
    map_key: str = Field(..., max_length=50)
    display_name: str = Field(..., max_length=100)
    biome_type: str = Field(..., max_length=50)
    weather_pattern: Optional[str]=None
    difficulty_rating: Union[int, float] = Field(...)
    traffic_density: str = Field(..., max_length=20)
    is_active: Union[int, float] = Field(...)
    preview_video_url: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostMultiplayerLobbies(BaseModel):
    host_user_id: Union[int, float] = Field(...)
    map_id: Union[int, float] = Field(...)
    race_mode_id: Union[int, float] = Field(...)
    lobby_status: str = Field(..., max_length=20)
    max_players: Union[int, float] = Field(...)
    current_players: Union[int, float] = Field(...)
    is_private: Union[int, float] = Field(...)
    invite_code: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutMultiplayerLobbiesId(BaseModel):
    id: str = Field(..., max_length=100)
    host_user_id: Union[int, float] = Field(...)
    map_id: Union[int, float] = Field(...)
    race_mode_id: Union[int, float] = Field(...)
    lobby_status: str = Field(..., max_length=20)
    max_players: Union[int, float] = Field(...)
    current_players: Union[int, float] = Field(...)
    is_private: Union[int, float] = Field(...)
    invite_code: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostLeaderboard(BaseModel):
    user_id: Union[int, float] = Field(...)
    total_wins: Union[int, float] = Field(...)
    best_lap_ms: Optional[Union[int, float]]=None
    rank_points: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutLeaderboardId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    total_wins: Union[int, float] = Field(...)
    best_lap_ms: Optional[Union[int, float]]=None
    rank_points: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostDriftChallengeScores(BaseModel):
    user_id: Union[int, float] = Field(...)
    map_id: Union[int, float] = Field(...)
    car_id: Union[int, float] = Field(...)
    character_id: Optional[Union[int, float]]=None
    score: Union[int, float] = Field(...)
    max_angle_degrees: Optional[Any]=None
    longest_chain: Union[int, float] = Field(...)
    session_duration_ms: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutDriftChallengeScoresId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    map_id: Union[int, float] = Field(...)
    car_id: Union[int, float] = Field(...)
    character_id: Optional[Union[int, float]]=None
    score: Union[int, float] = Field(...)
    max_angle_degrees: Optional[Any]=None
    longest_chain: Union[int, float] = Field(...)
    session_duration_ms: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPoliceChaseRecords(BaseModel):
    user_id: Union[int, float] = Field(...)
    map_id: Union[int, float] = Field(...)
    character_id: Optional[Union[int, float]]=None
    car_id: Union[int, float] = Field(...)
    max_stars_reached: Union[int, float] = Field(...)
    escaped: Union[int, float] = Field(...)
    duration_ms: Optional[Union[int, float]]=None
    cops_evaded: Union[int, float] = Field(...)
    roadblocks_passed: Union[int, float] = Field(...)
    xp_earned: Union[int, float] = Field(...)
    currency_earned: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutPoliceChaseRecordsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    map_id: Union[int, float] = Field(...)
    character_id: Optional[Union[int, float]]=None
    car_id: Union[int, float] = Field(...)
    max_stars_reached: Union[int, float] = Field(...)
    escaped: Union[int, float] = Field(...)
    duration_ms: Optional[Union[int, float]]=None
    cops_evaded: Union[int, float] = Field(...)
    roadblocks_passed: Union[int, float] = Field(...)
    xp_earned: Union[int, float] = Field(...)
    currency_earned: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostLobbyParticipants(BaseModel):
    lobby_id: Union[int, float] = Field(...)
    user_id: Union[int, float] = Field(...)
    car_id: Union[int, float] = Field(...)
    character_id: Optional[Union[int, float]]=None
    is_ready: Union[int, float] = Field(...)
    joined_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutLobbyParticipantsId(BaseModel):
    id: str = Field(..., max_length=100)
    lobby_id: Union[int, float] = Field(...)
    user_id: Union[int, float] = Field(...)
    car_id: Union[int, float] = Field(...)
    character_id: Optional[Union[int, float]]=None
    is_ready: Union[int, float] = Field(...)
    joined_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlayerInventory(BaseModel):
    user_id: Union[int, float] = Field(...)
    cosmetic_item_id: Union[int, float] = Field(...)
    acquired_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutPlayerInventoryId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    cosmetic_item_id: Union[int, float] = Field(...)
    acquired_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostCosmeticItems(BaseModel):
    item_type: str = Field(..., max_length=30)
    item_name: str = Field(..., max_length=100)
    unlock_cost: Union[int, float] = Field(...)
    rarity_tier: str = Field(..., max_length=20)
    preview_image_url: Optional[str]=None
    is_active: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutCosmeticItemsId(BaseModel):
    id: str = Field(..., max_length=100)
    item_type: str = Field(..., max_length=30)
    item_name: str = Field(..., max_length=100)
    unlock_cost: Union[int, float] = Field(...)
    rarity_tier: str = Field(..., max_length=20)
    preview_image_url: Optional[str]=None
    is_active: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostCarCustomizations(BaseModel):
    car_id: Union[int, float] = Field(...)
    paint_finish: str = Field(..., max_length=30)
    paint_color_hex: Optional[str]=None
    body_kit_id: Optional[Union[int, float]]=None
    spoiler_id: Optional[Union[int, float]]=None
    rim_id: Optional[Union[int, float]]=None
    window_tint: Optional[str]=None
    underglow_color: Optional[str]=None
    decal_id: Optional[Union[int, float]]=None
    turbo_tier: Union[int, float] = Field(...)
    nitro_tier: Union[int, float] = Field(...)
    suspension_tier: Union[int, float] = Field(...)
    tire_tier: Union[int, float] = Field(...)
    current_damage_level: Union[int, float] = Field(...)
    neon_underglow_active: Union[int, float] = Field(...)
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutCarCustomizationsId(BaseModel):
    id: str = Field(..., max_length=100)
    car_id: Union[int, float] = Field(...)
    paint_finish: str = Field(..., max_length=30)
    paint_color_hex: Optional[str]=None
    body_kit_id: Optional[Union[int, float]]=None
    spoiler_id: Optional[Union[int, float]]=None
    rim_id: Optional[Union[int, float]]=None
    window_tint: Optional[str]=None
    underglow_color: Optional[str]=None
    decal_id: Optional[Union[int, float]]=None
    turbo_tier: Union[int, float] = Field(...)
    nitro_tier: Union[int, float] = Field(...)
    suspension_tier: Union[int, float] = Field(...)
    tire_tier: Union[int, float] = Field(...)
    current_damage_level: Union[int, float] = Field(...)
    neon_underglow_active: Union[int, float] = Field(...)
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostRaceSessions(BaseModel):
    map_id: Union[int, float] = Field(...)
    race_mode_id: Union[int, float] = Field(...)
    session_status: str = Field(..., max_length=20)
    weather_override: Optional[str]=None
    total_laps: Union[int, float] = Field(...)
    is_multiplayer: Union[int, float] = Field(...)
    started_at_dt: Optional[str]=None
    ended_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutRaceSessionsId(BaseModel):
    id: str = Field(..., max_length=100)
    map_id: Union[int, float] = Field(...)
    race_mode_id: Union[int, float] = Field(...)
    session_status: str = Field(..., max_length=20)
    weather_override: Optional[str]=None
    total_laps: Union[int, float] = Field(...)
    is_multiplayer: Union[int, float] = Field(...)
    started_at_dt: Optional[str]=None
    ended_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostRankSeasonRewards(BaseModel):
    season_id: Union[int, float] = Field(...)
    rank_tier: str = Field(..., max_length=30)
    reward_type: str = Field(..., max_length=30)
    reward_value: Union[int, float] = Field(...)
    reward_description: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutRankSeasonRewardsId(BaseModel):
    id: str = Field(..., max_length=100)
    season_id: Union[int, float] = Field(...)
    rank_tier: str = Field(..., max_length=30)
    reward_type: str = Field(..., max_length=30)
    reward_value: Union[int, float] = Field(...)
    reward_description: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostRepairShops(BaseModel):
    shop_name: str = Field(..., max_length=100)
    map_id: Union[int, float] = Field(...)
    repair_cost_per_unit: Union[int, float] = Field(...)
    fuel_cost_per_unit: Union[int, float] = Field(...)
    world_x_position: Optional[Any]=None
    world_y_position: Optional[Any]=None
    world_z_position: Optional[Any]=None
    is_active: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutRepairShopsId(BaseModel):
    id: str = Field(..., max_length=100)
    shop_name: str = Field(..., max_length=100)
    map_id: Union[int, float] = Field(...)
    repair_cost_per_unit: Union[int, float] = Field(...)
    fuel_cost_per_unit: Union[int, float] = Field(...)
    world_x_position: Optional[Any]=None
    world_y_position: Optional[Any]=None
    world_z_position: Optional[Any]=None
    is_active: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostRaceModes(BaseModel):
    mode_key: str = Field(..., max_length=50)
    display_name: str = Field(..., max_length=100)
    description: Optional[str]=None
    entry_fee: Union[int, float] = Field(...)
    xp_multiplier: Any = Field(...)
    currency_multiplier: Any = Field(...)
    min_players: Union[int, float] = Field(...)
    max_players: Union[int, float] = Field(...)
    is_active: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutRaceModesId(BaseModel):
    id: str = Field(..., max_length=100)
    mode_key: str = Field(..., max_length=50)
    display_name: str = Field(..., max_length=100)
    description: Optional[str]=None
    entry_fee: Union[int, float] = Field(...)
    xp_multiplier: Any = Field(...)
    currency_multiplier: Any = Field(...)
    min_players: Union[int, float] = Field(...)
    max_players: Union[int, float] = Field(...)
    is_active: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostRaceResults(BaseModel):
    user_id: Union[int, float] = Field(...)
    character_id: Optional[Union[int, float]]=None
    map_name: str = Field(..., max_length=50)
    finish_position: Optional[Union[int, float]]=None
    lap_time_ms: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutRaceResultsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    character_id: Optional[Union[int, float]]=None
    map_name: str = Field(..., max_length=50)
    finish_position: Optional[Union[int, float]]=None
    lap_time_ms: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostRankSeasons(BaseModel):
    season_name: str = Field(..., max_length=100)
    season_number: Union[int, float] = Field(...)
    starts_at_dt: str = Field(..., max_length=100)
    ends_at_dt: str = Field(..., max_length=100)
    is_active: Union[int, float] = Field(...)
    reward_description: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutRankSeasonsId(BaseModel):
    id: str = Field(..., max_length=100)
    season_name: str = Field(..., max_length=100)
    season_number: Union[int, float] = Field(...)
    starts_at_dt: str = Field(..., max_length=100)
    ends_at_dt: str = Field(..., max_length=100)
    is_active: Union[int, float] = Field(...)
    reward_description: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostStoryMissions(BaseModel):
    mission_title: str = Field(..., max_length=150)
    mission_description: Optional[str]=None
    map_id: Union[int, float] = Field(...)
    sequence_order: Union[int, float] = Field(...)
    xp_reward: Union[int, float] = Field(...)
    currency_reward: Union[int, float] = Field(...)
    unlock_condition: Optional[str]=None
    cutscene_url: Optional[str]=None
    is_active: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutStoryMissionsId(BaseModel):
    id: str = Field(..., max_length=100)
    mission_title: str = Field(..., max_length=150)
    mission_description: Optional[str]=None
    map_id: Union[int, float] = Field(...)
    sequence_order: Union[int, float] = Field(...)
    xp_reward: Union[int, float] = Field(...)
    currency_reward: Union[int, float] = Field(...)
    unlock_condition: Optional[str]=None
    cutscene_url: Optional[str]=None
    is_active: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostRaceSessionResults(BaseModel):
    session_id: Union[int, float] = Field(...)
    user_id: Union[int, float] = Field(...)
    car_id: Union[int, float] = Field(...)
    character_id: Optional[Union[int, float]]=None
    finish_position: Optional[Union[int, float]]=None
    lap_time_ms: Optional[Union[int, float]]=None
    total_race_time_ms: Optional[Union[int, float]]=None
    drift_score: Union[int, float] = Field(...)
    police_escaped: Union[int, float] = Field(...)
    police_stars_reached: Union[int, float] = Field(...)
    nitro_used_count: Union[int, float] = Field(...)
    xp_earned: Union[int, float] = Field(...)
    currency_earned: Union[int, float] = Field(...)
    dnf: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutRaceSessionResultsId(BaseModel):
    id: str = Field(..., max_length=100)
    session_id: Union[int, float] = Field(...)
    user_id: Union[int, float] = Field(...)
    car_id: Union[int, float] = Field(...)
    character_id: Optional[Union[int, float]]=None
    finish_position: Optional[Union[int, float]]=None
    lap_time_ms: Optional[Union[int, float]]=None
    total_race_time_ms: Optional[Union[int, float]]=None
    drift_score: Union[int, float] = Field(...)
    police_escaped: Union[int, float] = Field(...)
    police_stars_reached: Union[int, float] = Field(...)
    nitro_used_count: Union[int, float] = Field(...)
    xp_earned: Union[int, float] = Field(...)
    currency_earned: Union[int, float] = Field(...)
    dnf: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetCarCatalogIdQueryParams(BaseModel):
    """Query parameter validation for get_car_catalog_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCarCatalogIdQueryParams(BaseModel):
    """Query parameter validation for delete_car_catalog_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCharactersIdQueryParams(BaseModel):
    """Query parameter validation for get_characters_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCharactersIdQueryParams(BaseModel):
    """Query parameter validation for delete_characters_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetFuelTransactionsIdQueryParams(BaseModel):
    """Query parameter validation for get_fuel_transactions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteFuelTransactionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_fuel_transactions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPlayerProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_player_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCarsIdQueryParams(BaseModel):
    """Query parameter validation for get_cars_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPlayerCharactersIdQueryParams(BaseModel):
    """Query parameter validation for get_player_characters_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePlayerCharactersIdQueryParams(BaseModel):
    """Query parameter validation for delete_player_characters_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPlayerFriendsIdQueryParams(BaseModel):
    """Query parameter validation for get_player_friends_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePlayerFriendsIdQueryParams(BaseModel):
    """Query parameter validation for delete_player_friends_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCarsIdQueryParams(BaseModel):
    """Query parameter validation for delete_cars_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePlayerProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_player_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPlayerMissionProgressIdQueryParams(BaseModel):
    """Query parameter validation for get_player_mission_progress_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePlayerMissionProgressIdQueryParams(BaseModel):
    """Query parameter validation for delete_player_mission_progress_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPlayerAchievementsIdQueryParams(BaseModel):
    """Query parameter validation for get_player_achievements_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePlayerAchievementsIdQueryParams(BaseModel):
    """Query parameter validation for delete_player_achievements_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetLeaderboardEntriesIdQueryParams(BaseModel):
    """Query parameter validation for get_leaderboard_entries_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteLeaderboardEntriesIdQueryParams(BaseModel):
    """Query parameter validation for delete_leaderboard_entries_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPlayerSeasonRewardsIdQueryParams(BaseModel):
    """Query parameter validation for get_player_season_rewards_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePlayerSeasonRewardsIdQueryParams(BaseModel):
    """Query parameter validation for delete_player_season_rewards_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetMapsIdQueryParams(BaseModel):
    """Query parameter validation for get_maps_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMapsIdQueryParams(BaseModel):
    """Query parameter validation for delete_maps_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetMultiplayerLobbiesIdQueryParams(BaseModel):
    """Query parameter validation for get_multiplayer_lobbies_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMultiplayerLobbiesIdQueryParams(BaseModel):
    """Query parameter validation for delete_multiplayer_lobbies_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetLeaderboardIdQueryParams(BaseModel):
    """Query parameter validation for get_leaderboard_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteLeaderboardIdQueryParams(BaseModel):
    """Query parameter validation for delete_leaderboard_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetDriftChallengeScoresIdQueryParams(BaseModel):
    """Query parameter validation for get_drift_challenge_scores_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteDriftChallengeScoresIdQueryParams(BaseModel):
    """Query parameter validation for delete_drift_challenge_scores_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPoliceChaseRecordsIdQueryParams(BaseModel):
    """Query parameter validation for get_police_chase_records_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePoliceChaseRecordsIdQueryParams(BaseModel):
    """Query parameter validation for delete_police_chase_records_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetLobbyParticipantsIdQueryParams(BaseModel):
    """Query parameter validation for get_lobby_participants_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteLobbyParticipantsIdQueryParams(BaseModel):
    """Query parameter validation for delete_lobby_participants_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPlayerInventoryIdQueryParams(BaseModel):
    """Query parameter validation for get_player_inventory_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePlayerInventoryIdQueryParams(BaseModel):
    """Query parameter validation for delete_player_inventory_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCosmeticItemsIdQueryParams(BaseModel):
    """Query parameter validation for get_cosmetic_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCosmeticItemsIdQueryParams(BaseModel):
    """Query parameter validation for delete_cosmetic_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCarCustomizationsIdQueryParams(BaseModel):
    """Query parameter validation for get_car_customizations_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCarCustomizationsIdQueryParams(BaseModel):
    """Query parameter validation for delete_car_customizations_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetRaceSessionsIdQueryParams(BaseModel):
    """Query parameter validation for get_race_sessions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteRaceSessionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_race_sessions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetRankSeasonRewardsIdQueryParams(BaseModel):
    """Query parameter validation for get_rank_season_rewards_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteRankSeasonRewardsIdQueryParams(BaseModel):
    """Query parameter validation for delete_rank_season_rewards_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetRepairShopsIdQueryParams(BaseModel):
    """Query parameter validation for get_repair_shops_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteRepairShopsIdQueryParams(BaseModel):
    """Query parameter validation for delete_repair_shops_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetRaceModesIdQueryParams(BaseModel):
    """Query parameter validation for get_race_modes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteRaceModesIdQueryParams(BaseModel):
    """Query parameter validation for delete_race_modes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetRaceResultsIdQueryParams(BaseModel):
    """Query parameter validation for get_race_results_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteRaceResultsIdQueryParams(BaseModel):
    """Query parameter validation for delete_race_results_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetRankSeasonsIdQueryParams(BaseModel):
    """Query parameter validation for get_rank_seasons_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteRankSeasonsIdQueryParams(BaseModel):
    """Query parameter validation for delete_rank_seasons_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetStoryMissionsIdQueryParams(BaseModel):
    """Query parameter validation for get_story_missions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteStoryMissionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_story_missions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetRaceSessionResultsIdQueryParams(BaseModel):
    """Query parameter validation for get_race_session_results_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteRaceSessionResultsIdQueryParams(BaseModel):
    """Query parameter validation for delete_race_session_results_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
