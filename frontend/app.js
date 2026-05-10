// Gaming Performance Analytics & Strategy Optimizer Dashboard
const API_BASE = 'http://localhost:5000/api';

const Dashboard = () => {
    const [activeTab, setActiveTab] = React.useState('overview');
    const [playerId, setPlayerId] = React.useState('player123');
    const [opponentId, setOpponentId] = React.useState('opponent456');
    const [playerAnalytics, setPlayerAnalytics] = React.useState(null);
    const [opponentProfile, setOpponentProfile] = React.useState(null);
    const [prediction, setPrediction] = React.useState(null);
    const [strategy, setStrategy] = React.useState(null);
    const [improvements, setImprovements] = React.useState(null);
    const [loading, setLoading] = React.useState(false);
    const [message, setMessage] = React.useState(null);
    const [availableMoves, setAvailableMoves] = React.useState([]);
    const [gameData, setGameData] = React.useState({
        sessionId: null,
        isRecording: false,
        moveCount: 0
    });

    // Fetch available moves from library
    const fetchAvailableMoves = async () => {
        try {
            const response = await fetch(`${API_BASE}/moves`);
            const data = await response.json();
            if (data.moves) {
                setAvailableMoves(data.moves);
            }
        } catch (error) {
            console.error('Failed to load available moves');
        }
    };

    // Fetch player analytics
    const fetchPlayerAnalytics = async () => {
        setLoading(true);
        try {
            const response = await fetch(`${API_BASE}/analytics/player/${playerId}?days=30`);
            const data = await response.json();
            setPlayerAnalytics(data);
            setMessage({ type: 'success', text: 'Player analytics loaded!' });
        } catch (error) {
            setMessage({ type: 'error', text: 'Failed to load player analytics' });
        }
        setLoading(false);
    };

    // Fetch opponent profile
    const fetchOpponentProfile = async () => {
        setLoading(true);
        try {
            const response = await fetch(`${API_BASE}/analytics/opponent/${opponentId}?days=30`);
            const data = await response.json();
            setOpponentProfile(data);
            setMessage({ type: 'success', text: 'Opponent profile loaded!' });
        } catch (error) {
            setMessage({ type: 'error', text: 'Failed to load opponent profile' });
        }
        setLoading(false);
    };

    // Predict opponent's next move
    const predictOpponentMove = async () => {
        setLoading(true);
        try {
            const response = await fetch(`${API_BASE}/predict/opponent-move/${opponentId}`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ context: { game_phase: 'mid-game' } })
            });
            const data = await response.json();
            setPrediction(data);
            setMessage({ type: 'success', text: 'Prediction generated!' });
        } catch (error) {
            setMessage({ type: 'error', text: 'Failed to generate prediction' });
        }
        setLoading(false);
    };

    // Get optimized strategy
    const getOptimizedStrategy = async () => {
        setLoading(true);
        try {
            const winRate = playerAnalytics?.win_rate || 0.5;
            const response = await fetch(`${API_BASE}/strategies/optimize`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({
                    player_id: playerId,
                    opponent_id: opponentId
                })
            });
            const data = await response.json();
            setStrategy(data);
            setMessage({ type: 'success', text: 'Strategy optimized!' });
        } catch (error) {
            setMessage({ type: 'error', text: 'Failed to optimize strategy' });
        }
        setLoading(false);
    };

    // Get improvement suggestions
    const getImprovements = async () => {
        setLoading(true);
        try {
            const winRate = playerAnalytics?.win_rate || 0.5;
            const response = await fetch(`${API_BASE}/strategies/suggest`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({
                    player_id: playerId,
                    current_win_rate: winRate
                })
            });
            const data = await response.json();
            setImprovements(data);
            setMessage({ type: 'success', text: 'Improvement suggestions generated!' });
        } catch (error) {
            setMessage({ type: 'error', text: 'Failed to generate suggestions' });
        }
        setLoading(false);
    };

    // Start new game session
    const startGameSession = async () => {
        setLoading(true);
        try {
            const response = await fetch(`${API_BASE}/session`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({
                    player_id: playerId,
                    opponent_id: opponentId,
                    game_type: 'ranked',
                    metadata: { started_at: new Date().toISOString() }
                })
            });
            const data = await response.json();
            setGameData({
                sessionId: data.session_id,
                isRecording: true,
                moveCount: 0
            });
            setMessage({ type: 'success', text: 'Game session started! Recording moves...' });
        } catch (error) {
            setMessage({ type: 'error', text: 'Failed to start game session' });
        }
        setLoading(false);
    };

    // Record a move
    const recordMove = async (moveType) => {
        if (!gameData.sessionId) {
            setMessage({ type: 'warning', text: 'Start a game session first!' });
            return;
        }

        try {
            await fetch(`${API_BASE}/session/${gameData.sessionId}/move`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({
                    player_id: playerId,
                    move_type: moveType,
                    move_details: { timestamp: new Date().toISOString() },
                    outcome: Math.random() > 0.3 ? 'hit' : 'miss'
                })
            });
            setGameData(prev => ({ ...prev, moveCount: prev.moveCount + 1 }));
            setMessage({ type: 'success', text: `Move recorded: ${moveType}` });
        } catch (error) {
            setMessage({ type: 'error', text: 'Failed to record move' });
        }
    };

    // End game session
    const endGameSession = async (result) => {
        if (!gameData.sessionId) return;

        setLoading(true);
        try {
            await fetch(`${API_BASE}/session/${gameData.sessionId}/end`, {
                method: 'PUT',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({
                    result: result,
                    player_score: Math.floor(Math.random() * 100),
                    opponent_score: Math.floor(Math.random() * 100)
                })
            });
            setGameData({ sessionId: null, isRecording: false, moveCount: 0 });
            setMessage({ type: 'success', text: `Game ended with result: ${result}!` });
        } catch (error) {
            setMessage({ type: 'error', text: 'Failed to end game session' });
        }
        setLoading(false);
    };

    // Auto-load data on mount
    React.useEffect(() => {
        fetchPlayerAnalytics();
        fetchOpponentProfile();
        fetchAvailableMoves();
    }, []);

    return (
        <div className="container">
            <header>
                <h1>🎮 Gaming Performance Analytics & Strategy Optimizer</h1>
                <p>Predict opponent moves, optimize your strategies, and increase your win rate</p>
            </header>

            {message && (
                <div className={`alert alert-${message.type}`}>
                    {message.text}
                </div>
            )}

            <div className="content-grid" style={{ gridColumn: '1/-1', marginBottom: '20px' }}>
                <div className="form-group" style={{ display: 'flex', gap: '10px', gridColumn: '1/-1' }}>
                    <input
                        type="text"
                        placeholder="Your Player ID"
                        value={playerId}
                        onChange={(e) => setPlayerId(e.target.value)}
                    />
                    <input
                        type="text"
                        placeholder="Opponent ID"
                        value={opponentId}
                        onChange={(e) => setOpponentId(e.target.value)}
                    />
                    <button className="btn" onClick={() => { fetchPlayerAnalytics(); fetchOpponentProfile(); }}>
                        Load Data
                    </button>
                </div>
            </div>

            <div className="nav-tabs">
                <button
                    className={activeTab === 'overview' ? 'active' : ''}
                    onClick={() => setActiveTab('overview')}
                >
                    📊 Overview
                </button>
                <button
                    className={activeTab === 'gameSession' ? 'active' : ''}
                    onClick={() => setActiveTab('gameSession')}
                >
                    🎯 Game Session
                </button>
                <button
                    className={activeTab === 'moveLibrary' ? 'active' : ''}
                    onClick={() => setActiveTab('moveLibrary')}
                >
                    📚 Move Library
                </button>
                <button
                    className={activeTab === 'prediction' ? 'active' : ''}
                    onClick={() => setActiveTab('prediction')}
                >
                    🔮 Predictions
                </button>
                <button
                    className={activeTab === 'strategy' ? 'active' : ''}
                    onClick={() => setActiveTab('strategy')}
                >
                    ♟️ Strategies
                </button>
                <button
                    className={activeTab === 'improvements' ? 'active' : ''}
                    onClick={() => setActiveTab('improvements')}
                >
                    📈 Improvements
                </button>
            </div>

            {/* Overview Tab */}
            {activeTab === 'overview' && (
                <div className="content-grid">
                    {loading && <div className="loading"><div className="spinner"></div>Loading...</div>}

                    {playerAnalytics && (
                        <div className="card">
                            <h2>📊 Your Performance</h2>
                            <div className="stat">
                                <span>Total Games:</span>
                                <span>{playerAnalytics.total_games}</span>
                            </div>
                            <div className="stat">
                                <span>Wins:</span>
                                <span className="badge badge-success">{playerAnalytics.wins}</span>
                            </div>
                            <div className="stat">
                                <span>Losses:</span>
                                <span className="badge badge-warning">{playerAnalytics.losses}</span>
                            </div>
                            <div className="stat">
                                <span>Draws:</span>
                                <span className="badge">{playerAnalytics.draws}</span>
                            </div>
                            <h3>Win Rate</h3>
                            <div className="progress-bar">
                                <div
                                    className="progress-fill"
                                    style={{ width: `${(playerAnalytics.win_rate * 100)}%` }}
                                >
                                    {(playerAnalytics.win_rate * 100).toFixed(1)}%
                                </div>
                            </div>
                            <div className="stat">
                                <span>Avg Score:</span>
                                <span>{playerAnalytics.average_score?.toFixed(1) || 'N/A'}</span>
                            </div>
                        </div>
                    )}

                    {playerAnalytics?.top_moves && playerAnalytics.top_moves.length > 0 && (
                        <div className="card">
                            <h2>🔝 Your Top Moves</h2>
                            {playerAnalytics.top_moves.map((move, idx) => (
                                <div key={idx} className="stat">
                                    <span>{idx + 1}. {move.move.charAt(0).toUpperCase() + move.move.slice(1)}</span>
                                    <span className="badge">{move.count} uses</span>
                                </div>
                            ))}
                        </div>
                    )}

                    {opponentProfile && (
                        <div className="card">
                            <h2>👹 Opponent Profile</h2>
                            <div className="stat">
                                <span>Total Moves Recorded:</span>
                                <span>{opponentProfile.total_moves}</span>
                            </div>
                            { opponentProfile.favorite_move && (
                                <div className="stat">
                                    <span>Favorite Move:</span>
                                    <span className="badge badge-secondary">{opponentProfile.favorite_move}</span>
                                </div>
                            )}
                            <h3>Move Distribution</h3>
                            {opponentProfile.move_distribution &&
                                Object.entries(opponentProfile.move_distribution).map(([move, count]) => (
                                    <div key={move} className="stat">
                                        <span>{move}</span>
                                        <span>{count}</span>
                                    </div>
                                ))}
                        </div>
                    )}
                </div>
            )}

            {/* Game Session Tab */}
            {activeTab === 'gameSession' && (
                <div className="content-grid">
                    <div className="card full-width">
                        <h2>🎯 Game Session Recorder</h2>
                        {!gameData.isRecording ? (
                            <div>
                                <p style={{ marginBottom: '15px', color: '#666' }}>
                                    Start recording a new game session to track your moves and performance.
                                </p>
                                <button className="btn btn-success" onClick={startGameSession}>
                                    ▶️ Start Game Session
                                </button>
                            </div>
                        ) : (
                            <div>
                                <div className="alert alert-info">
                                    🔴 Recording in progress...
                                    <div style={{ marginTop: '10px', fontSize: '1.2em', fontWeight: 'bold', color: '#1976d2' }}>
                                        Moves recorded: {gameData.moveCount}
                                    </div>
                                </div>

                                <h3 style={{ marginTop: '20px' }}>Record Your Moves</h3>
                                <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(120px, 1fr))', gap: '10px', marginBottom: '20px' }}>
                                    {availableMoves && availableMoves.length > 0 ? (
                                        availableMoves.map(move => (
                                            <button
                                                key={move.move_id}
                                                className="btn"
                                                onClick={() => recordMove(move.move_id)}
                                                title={move.description}
                                                style={{ textTransform: 'capitalize' }}
                                            >
                                                {move.name}
                                            </button>
                                        ))
                                    ) : (
                                        ['attack', 'defend', 'skill', 'dodge', 'counter', 'combo'].map(move => (
                                            <button
                                                key={move}
                                                className="btn"
                                                onClick={() => recordMove(move)}
                                                style={{ textTransform: 'capitalize' }}
                                            >
                                                {move}
                                            </button>
                                        ))
                                    )}
                                </div>

                                <h3>End Game</h3>
                                <div style={{ display: 'grid', gridTemplateColumns: 'repeat(3, 1fr)', gap: '10px' }}>
                                    <button className="btn btn-success" onClick={() => endGameSession('win')}>
                                        ✅ I Won
                                    </button>
                                    <button className="btn" onClick={() => endGameSession('draw')}>
                                        🤝 Draw
                                    </button>
                                    <button className="btn btn-secondary" onClick={() => endGameSession('loss')}>
                                        ❌ I Lost
                                    </button>
                                </div>
                            </div>
                        )}
                    </div>
                </div>
            )}

            {/* Move Library Tab */}
            {activeTab === 'moveLibrary' && (
                <div className="content-grid">
                    <div className="card full-width">
                        <h2>📚 Available Moves</h2>
                        <p style={{ marginBottom: '20px', color: '#666' }}>
                            Browse all available moves in the game. Learn their properties, damage, and effectiveness.
                        </p>

                        {availableMoves && availableMoves.length > 0 ? (
                            <div>
                                {['offensive', 'defensive', 'special', 'utility'].map(category => {
                                    const movesInCategory = availableMoves.filter(m => m.category === category);
                                    if (movesInCategory.length === 0) return null;

                                    const categoryEmoji = {
                                        'offensive': '⚔️',
                                        'defensive': '🛡️',
                                        'special': '✨',
                                        'utility': '🔧'
                                    };

                                    return (
                                        <div key={category} style={{ marginBottom: '30px' }}>
                                            <h3>{categoryEmoji[category]} {category.charAt(0).toUpperCase() + category.slice(1)} Moves</h3>
                                            <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fill, minmax(300px, 1fr))', gap: '15px' }}>
                                                {movesInCategory.map(move => (
                                                    <div key={move.move_id} style={{
                                                        background: '#f9f9f9',
                                                        border: '1px solid #ddd',
                                                        borderRadius: '8px',
                                                        padding: '15px',
                                                        borderLeft: '4px solid #667eea'
                                                    }}>
                                                        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '10px' }}>
                                                            <h4 style={{ margin: 0, color: '#667eea' }}>{move.name}</h4>
                                                            <span className="badge">{move.category}</span>
                                                        </div>
                                                        <p style={{ margin: '8px 0', color: '#666', fontSize: '0.9em' }}>
                                                            {move.description}
                                                        </p>
                                                        <div style={{ marginTop: '12px', paddingTop: '12px', borderTop: '1px solid #e0e0e0' }}>
                                                            <div className="stat" style={{ marginBottom: '6px' }}>
                                                                <span style={{ fontSize: '0.9em' }}>Damage:</span>
                                                                <span style={{ fontWeight: 'bold', color: '#f44336' }}>{move.base_damage}</span>
                                                            </div>
                                                            <div className="stat" style={{ marginBottom: '6px' }}>
                                                                <span style={{ fontSize: '0.9em' }}>Accuracy:</span>
                                                                <span style={{ fontWeight: 'bold', color: '#2196f3' }}>{(move.accuracy * 100).toFixed(0)}%</span>
                                                            </div>
                                                            <div className="stat" style={{ marginBottom: '6px' }}>
                                                                <span style={{ fontSize: '0.9em' }}>Speed:</span>
                                                                <span style={{ fontWeight: 'bold', color: '#ff9800' }}>{move.speed}x</span>
                                                            </div>
                                                            <div className="stat" style={{ marginBottom: '6px' }}>
                                                                <span style={{ fontSize: '0.9em' }}>Energy:</span>
                                                                <span style={{ fontWeight: 'bold', color: '#4caf50' }}>{move.energy_cost}</span>
                                                            </div>
                                                            <div className="stat">
                                                                <span style={{ fontSize: '0.9em' }}>Range:</span>
                                                                <span style={{ fontWeight: 'bold', color: '#9c27b0', textTransform: 'capitalize' }}>{move.range_type}</span>
                                                            </div>
                                                        </div>
                                                    </div>
                                                ))}
                                            </div>
                                        </div>
                                    );
                                })}
                            </div>
                        ) : (
                            <div className="alert alert-info">
                                Loading move library...
                            </div>
                        )}
                    </div>
                </div>
            )}

            {/* Prediction Tab */}
            {activeTab === 'prediction' && (
                <div className="content-grid">
                    <div className="card full-width">
                        <h2>🔮 Opponent Move Prediction</h2>
                        <p style={{ marginBottom: '15px', color: '#666' }}>
                            Analyze opponent patterns to predict their next moves with confidence scores.
                        </p>
                        <button className="btn" onClick={predictOpponentMove} disabled={loading}>
                            {loading ? 'Predicting...' : '🔍 Predict Next Move'}
                        </button>
                    </div>

                    {prediction && (
                        <div className="card full-width">
                            <h2>📊 Prediction Results</h2>
                            <div style={{ fontSize: '1.1em', marginBottom: '20px' }}>
                                <div className="stat">
                                    <span style={{ fontSize: '1.1em' }}>Predicted Next Move:</span>
                                    <span style={{ fontSize: '1.3em', fontWeight: 'bold', color: '#667eea', textTransform: 'capitalize' }}>
                                        {prediction.predicted_move}
                                    </span>
                                </div>
                                <div style={{ marginTop: '15px' }}>
                                    <span style={{ fontWeight: '600' }}>Confidence Level:</span>
                                    <div className="progress-bar" style={{ marginTop: '10px' }}>
                                        <div
                                            className="progress-fill"
                                            style={{ width: `${(prediction.confidence * 100)}%` }}
                                        >
                                            {(prediction.confidence * 100).toFixed(1)}%
                                        </div>
                                    </div>
                                </div>
                            </div>

                            {prediction.alternatives && prediction.alternatives.length > 0 && (
                                <div>
                                    <h3>Alternative Predictions</h3>
                                    {prediction.alternatives.map((alt, idx) => (
                                        <div key={idx} className="stat">
                                            <span style={{ textTransform: 'capitalize' }}>{alt.move}</span>
                                            <span>{(alt.probability * 100).toFixed(1)}%</span>
                                        </div>
                                    ))}
                                </div>
                            )}
                        </div>
                    )}
                </div>
            )}

            {/* Strategy Tab */}
            {activeTab === 'strategy' && (
                <div className="content-grid">
                    <div className="card full-width">
                        <h2>♟️ Strategy Optimization</h2>
                        <p style={{ marginBottom: '15px', color: '#666' }}>
                            Get personalized strategies optimized specifically for your current opponent.
                        </p>
                        <button className="btn" onClick={getOptimizedStrategy} disabled={loading}>
                            {loading ? 'Optimizing...' : '⚙️ Optimize Strategy'}
                        </button>
                    </div>

                    {strategy && (
                        <>
                            <div className="card full-width">
                                <h2>🎯 Recommended Strategy</h2>
                                <div style={{ fontSize: '1.5em', fontWeight: 'bold', color: '#667eea', marginBottom: '15px', textAlign: 'center' }}>
                                    {strategy.strategy}
                                </div>

                                <div className="stat" style={{ marginBottom: '20px' }}>
                                    <span>Expected Win Rate Improvement:</span>
                                    <span style={{ fontSize: '1.2em', color: '#10b981', fontWeight: 'bold' }}>
                                        +{(strategy.expected_improvement * 100).toFixed(1)}%
                                    </span>
                                </div>

                                {strategy.best_moves && strategy.best_moves.length > 0 && (
                                    <div>
                                        <h3>✅ Best Moves to Use</h3>
                                        <div className="move-list">
                                            {strategy.best_moves.map(move => (
                                                <span key={move} className="move-item badge badge-success" style={{ color: 'white' }}>
                                                    {move}
                                                </span>
                                            ))}
                                        </div>
                                    </div>
                                )}

                                {strategy.avoid && strategy.avoid.length > 0 && (
                                    <div style={{ marginTop: '20px' }}>
                                        <h3>❌ Moves to Avoid</h3>
                                        <div className="move-list">
                                            {strategy.avoid.map(move => (
                                                <span key={move} className="move-item badge-warning" style={{ background: '#fef3c7', color: '#92400e' }}>
                                                    {move}
                                                </span>
                                            ))}
                                        </div>
                                    </div>
                                )}
                            </div>

                            {strategy.tactics && strategy.tactics.length > 0 && (
                                <div className="card full-width">
                                    <h2>💡 Key Tactics</h2>
                                    {strategy.tactics.map((tactic, idx) => (
                                        <div key={idx} style={{ marginBottom: '12px', paddingBottom: '12px', borderBottom: '1px solid #f0f0f0' }}>
                                            <div style={{ display: 'flex', alignItems: 'flex-start', gap: '10px' }}>
                                                <span style={{ color: '#667eea', fontWeight: 'bold', minWidth: '25px' }}>
                                                    {idx + 1}.
                                                </span>
                                                <span>{tactic}</span>
                                            </div>
                                        </div>
                                    ))}
                                </div>
                            )}
                        </>
                    )}
                </div>
            )}

            {/* Improvements Tab */}
            {activeTab === 'improvements' && (
                <div className="content-grid">
                    <div className="card full-width">
                        <h2>📈 Win Rate Improvement Strategies</h2>
                        <p style={{ marginBottom: '15px', color: '#666' }}>
                            Personalized strategies to help you improve your win rate based on your playing style.
                        </p>
                        <button className="btn" onClick={getImprovements} disabled={loading}>
                            {loading ? 'Generating...' : '💪 Generate Improvement Plan'}
                        </button>
                    </div>

                    {improvements && improvements.strategies && improvements.strategies.length > 0 && (
                        <>
                            <div className="card full-width">
                                <h2>Current Performance</h2>
                                <div className="stat">
                                    <span>Current Win Rate:</span>
                                    <span style={{ fontSize: '1.3em', fontWeight: 'bold', color: '#667eea' }}>
                                        {(improvements.current_win_rate * 100).toFixed(1)}%
                                    </span>
                                </div>
                            </div>

                            {improvements.strategies.map((strat, idx) => (
                                <div className="card full-width" key={idx}>
                                    <h2>🎯 Strategy {idx + 1}: {strat.name}</h2>
                                    <p style={{ color: '#666', marginBottom: '15px' }}>{strat.description}</p>

                                    <div style={{ marginBottom: '15px' }}>
                                        <h3>Expected Improvement</h3>
                                        <div className="progress-bar">
                                            <div
                                                className="progress-fill"
                                                style={{ width: `${(strat.expected_boost * 100)}%` }}
                                            >
                                                +{(strat.expected_boost * 100).toFixed(1)}%
                                            </div>
                                        </div>
                                    </div>

                                    <h3>Action Items</h3>
                                    <ul style={{ marginLeft: '20px', color: '#333' }}>
                                        {strat.actions.map((action, aidx) => (
                                            <li key={aidx} style={{ marginBottom: '8px', lineHeight: '1.5' }}>
                                                {action}
                                            </li>
                                        ))}
                                    </ul>
                                </div>
                            ))}
                        </>
                    )}
                </div>
            )}
        </div>
    );
};

// Render root
ReactDOM.render(<Dashboard />, document.getElementById('root'));
